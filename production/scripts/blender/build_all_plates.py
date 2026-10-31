"""Create a separate review .blend using the validated baseline and per-plate motions."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_prototypeA_scene as base
from map_lighting import setup_map_lighting, validate_map_lighting


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-dir', type=Path, required=True)
    parser.add_argument('--motion', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    if not bpy.app.background:
        raise ValueError('Run in a separate background Blender process')
    if args.output.exists():
        raise FileExistsError('Choose a new .blend output path')
    base.GEOJSON_100MA_PATH = args.data_dir / 'reconstructed_pygplates_100.00Ma.geojson'
    base.GEOJSON_60MA_PATH = args.data_dir / 'reconstructed_pygplates_60.00Ma.geojson'
    base.MOTION_JSON_PATH = args.data_dir / 'plate501_motion_100Ma_to_60Ma.json'
    base.CAMERA_FOLLOW_INDIA = False
    base.CAMERA_FRAME = 300
    motion = json.loads(args.motion.read_text(encoding='utf-8'))
    features = json.loads(base.GEOJSON_100MA_PATH.read_text(encoding='utf-8'))['features']
    by_plate = {}
    for feature in features:
        plate = str(int(feature['properties']['PLATEID1']))
        by_plate.setdefault(plate, []).append(feature)
    assert set(by_plate) == set(motion['rotations']), 'Motion/geometry IDs differ'
    assert motion['frames'] == 600 and motion['reference_time_ma'] == 100 and motion['end_time_ma'] == 0
    expected_hash = hashlib.sha256(base.GEOJSON_100MA_PATH.read_bytes()).hexdigest()
    assert expected_hash in motion['inputs'].values(), 'Motion was generated for different geometry'
    bpy.ops.wm.read_factory_settings(use_empty=True)
    base.build_scene()
    scene = bpy.context.scene
    scene.name = 'PrototypeA_AllPlates_100_to_0Ma'
    world_collection = bpy.data.collections[base.WORLD_COLLECTION_NAME]
    # Remove only the known baseline's static context, in this fresh process.
    static_world = world_collection.objects['World_100Ma_Coastlines']
    static_curve = static_world.data
    bpy.data.objects.remove(static_world, do_unlink=True)
    bpy.data.curves.remove(static_curve)
    world_collection.name = 'GEO_World_Animated'
    material = bpy.data.materials['MAT_World_Context']
    animated = {'501': bpy.data.objects[base.ROOT_NAME]}
    india_root = animated['501']
    old_action = india_root.animation_data.action
    india_root.animation_data_clear()
    if old_action.users == 0:
        bpy.data.actions.remove(old_action)
    india_frames = [dict(frame=i + 1, axis_xyz=row[:3], angle_rad=row[3])
                    for i, row in enumerate(motion['rotations']['501'])]
    base.animate_root(india_root, india_frames)
    for plate, plate_features in sorted(by_plate.items(), key=lambda item: int(item[0])):
        if plate == '501':
            continue
        curve = bpy.data.curves.new('Plate_' + plate + '_Coastlines', 'CURVE')
        curve.dimensions = '3D'
        curve.bevel_depth = 0.0018
        curve.bevel_resolution = 0
        curve.resolution_u = 1
        for feature in plate_features:
            for ring in base.world_polygon_rings(feature['geometry']):
                points = base.ring_coordinates(ring, base.WORLD_RADIUS)
                if len(points) < 3:
                    continue
                spline = curve.splines.new('POLY')
                spline.points.add(len(points) - 1)
                for p, xyz in zip(spline.points, points):
                    p.co = (*xyz, 1)
                spline.use_cyclic_u = True
        obj = bpy.data.objects.new('Plate_' + plate + '_Coastlines', curve)
        world_collection.objects.link(obj)
        curve.materials.append(material)
        obj['plate_id'] = int(plate)
        rows = motion['rotations'][plate]
        assert len(rows) == 600
        base.animate_root(obj, [dict(frame=i + 1, axis_xyz=row[:3], angle_rad=row[3])
                                for i, row in enumerate(rows)])
        animated[plate] = obj
    scene['reconstruction_note'] = motion['geometry_policy']
    scene['motion_source_sha256'] = hashlib.sha256(args.motion.read_bytes()).hexdigest()
    scene['rotation_model'] = 'Muller_etal_2019_CombinedRotations.rot; anchor plate 0'
    scene['camera_note'] = 'Fixed India-facing midpoint camera; no camera tracking'
    # Recompose for the new 50 Ma midpoint rather than the old 80 Ma midpoint.
    old_camera = scene.camera
    old_camera_data = old_camera.data
    bpy.data.objects.remove(old_camera, do_unlink=True)
    bpy.data.cameras.remove(old_camera_data)
    bpy.data.collections.remove(bpy.data.collections['CAM_PrototypeA'])
    scene.frame_set(1)
    base.create_india_camera(bpy.data.collections[base.ROOT_COLLECTION_NAME], india_root,
                            [o for o in india_root.children if o.type == 'CURVE'],
                            {'frames': india_frames})
    bpy.context.view_layer.update()
    first = {}
    moving = []
    camera = scene.camera
    camera_matrix = camera.matrix_world.copy()
    earth = bpy.data.objects[base.EARTH_NAME]
    india_curves = [o for o in animated['501'].children if o.type == 'CURVE']
    for frame in (1, 300, 600):
        scene.frame_set(frame)
        bpy.context.view_layer.update()
        assert camera.matrix_world == camera_matrix, 'Camera moved'
        for plate, obj in animated.items():
            row = motion['rotations'][plate][frame - 1]
            expected = base.quaternion_from_record(dict(frame=frame, axis_xyz=row[:3], angle_rad=row[3]))
            actual = obj.matrix_world.to_quaternion().normalized()
            assert abs(actual.dot(expected)) > 1 - 1e-6, f'Rotation mismatch {plate} / {frame}'
            if frame == 1:
                first[plate] = actual.copy()
            elif frame == 600 and abs(first[plate].dot(actual)) < 1 - 1e-8:
                moving.append(plate)
        for vertex in earth.data.vertices:
            p = world_to_camera_view(scene, camera, earth.matrix_world @ vertex.co)
            assert 0 < p.x < 1 and 0 < p.y < 1 and p.z > 0, 'Globe clipped'
        for obj in india_curves:
            for spline in obj.data.splines:
                for point in spline.points:
                    xyz = obj.matrix_world @ Vector(point.co[:3])
                    p = world_to_camera_view(scene, camera, xyz)
                    assert 0 < p.x < 1 and 0 < p.y < 1, 'India outside camera frame'
                    assert xyz.dot(camera.location - xyz) > 0, 'India hidden behind globe'
    assert len(world_collection.objects) == len(by_plate) - 1
    assert not bpy.data.objects.get('World_100Ma_Coastlines')
    total_splines = sum(len(o.data.splines) for o in world_collection.objects) + sum(
        len(o.data.splines) for o in india_curves)
    assert total_splines == 1911, 'Unexpected count for supplied source snapshot'
    scene.frame_set(1)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                area.spaces.active.region_3d.view_perspective = 'CAMERA'
                area.spaces.active.shading.type = 'SOLID'
                area.spaces.active.shading.color_type = 'MATERIAL'
                area.spaces.active.overlay.show_overlays = False
    # Leave no selection outlines obscuring the coastline colors.
    for obj in scene.objects:
        obj.select_set(False)
    text = bpy.data.texts.new('ABOUT_THIS_BUILD')
    text.write('All 243 represented plate IDs use their own model rotations, 100 to 0 Ma.\n'
               'Fixed camera keeps the globe and India visible. Space plays; Numpad 0 shows camera.\n'
               'This is rigid transport of the 100 Ma coastline snapshot, not evolving coastline\n'
               'topology or deformation. Feature birth/death and shape changes are not modeled.\n'
               'No final India/Greater India feature selection is implied.\n')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    setup_map_lighting(scene)
    lighting_report = validate_map_lighting(scene)
    scene.render.engine = 'BLENDER_EEVEE'
    scene.eevee.taa_render_samples = 64
    bpy.ops.wm.save_as_mainfile(filepath=str(args.output.resolve()), compress=True)
    report = dict(status='PASS', blender=bpy.app.version_string, plate_ids=len(by_plate),
                  moving_plate_ids=len(moving), stationary_plate_ids=sorted(set(by_plate) - set(moving)),
                  world_objects=len(world_collection.objects), highlighted_india_objects=len(india_curves),
                  total_coastline_splines=total_splines, frames=[1, 600], fps=24, interval_ma=[100, 0],
                  sampled_frames=[1, 300, 600], per_plate_rotation_checks=True,
                  fixed_camera=True, full_globe_and_india_visible=True,
                  source_geometry_policy=motion['geometry_policy'], lighting=lighting_report)
    args.output.with_suffix('.validation.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
