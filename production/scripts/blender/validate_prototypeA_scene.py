"""Headless structural smoke test. No renders, saves, or third-party packages."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys
import struct
import traceback

import bpy
from mathutils import Quaternion, Vector


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def curve_signature(points):
    # Normalize the source to Blender's float32 storage before comparing rings.
    return tuple(tuple(struct.unpack('f', struct.pack('f', float(v)))[0]
                       for v in point[:3]) for point in points)


def source_rings(path, radius, plate_id):
    """Independent GeoJSON oracle; do not reuse the importer's filtering helper."""
    data = json.loads(path.read_text(encoding="utf-8"))
    included, excluded = Counter(), Counter()
    for feature in data["features"]:
        geometry = feature.get("geometry") or {}
        if geometry.get("type") == "Polygon":
            polygons = [geometry["coordinates"]]
        elif geometry.get("type") == "MultiPolygon":
            polygons = geometry["coordinates"]
        else:
            continue
        target = (excluded if str((feature.get("properties") or {}).get("PLATEID1"))
                  == str(plate_id) else included)
        for polygon in polygons:
            for ring in polygon:
                points = []
                for lon, lat in ring:
                    lon, lat = math.radians(lon), math.radians(lat)
                    point = (radius * math.cos(lat) * math.cos(lon),
                             radius * math.cos(lat) * math.sin(lon), radius * math.sin(lat))
                    if not points or point != points[-1]:
                        points.append(point)
                if len(points) >= 3:
                    target[curve_signature(points)] += 1
    return included, excluded


def snapshot(builder):
    root = bpy.data.collections.get(builder.ROOT_COLLECTION_NAME)
    require(root is not None, "Missing PrototypeA collection")
    collections = [root, *root.children_recursive]
    return {
        "collections": sorted(c.name for c in collections),
        "objects": sorted((o.name, o.type) for o in root.all_objects),
        # Include global names so duplicates outside the expected hierarchy cannot hide.
        "all_collections": sorted(c.name for c in bpy.data.collections),
        "all_objects": sorted(o.name for o in bpy.data.objects),
        "curve_splines": {o.name: len(o.data.splines) for o in root.all_objects
                          if o.type == "CURVE"},
    }


def inspect(builder, minimum, maximum):
    scene = bpy.context.scene
    prototype = bpy.data.collections.get(builder.ROOT_COLLECTION_NAME)
    require(prototype is not None and prototype.name in scene.collection.children,
            "PrototypeA must be a direct child of the scene")
    for name in (builder.GLOBE_COLLECTION_NAME, builder.WORLD_COLLECTION_NAME,
                 builder.INDIA_COLLECTION_NAME, builder.DEBUG_COLLECTION_NAME):
        require(name in prototype.children, "Missing owned child collection: " + name)
    globe = prototype.children[builder.GLOBE_COLLECTION_NAME]
    world_collection = prototype.children[builder.WORLD_COLLECTION_NAME]
    india = prototype.children[builder.INDIA_COLLECTION_NAME]
    debug = prototype.children[builder.DEBUG_COLLECTION_NAME]
    require(builder.EARTH_NAME in globe.objects, "Earth missing from GEO_Globe")
    earth = globe.objects[builder.EARTH_NAME]
    require(earth.type == "MESH", "Earth must be a mesh")
    require("Graticule" in globe.children and len(globe.children['Graticule'].objects) > 0,
            "Graticule geometry missing")
    world = world_collection.objects.get("World_100Ma_Coastlines")
    require(world is not None and world.type == "CURVE", "World coastline must be a CURVE")
    require(len(world_collection.all_objects) == 1, "World context must use one object")
    splines = world.data.splines
    require(minimum <= len(splines) <= maximum,
            f"World spline count {len(splines)} outside expected range {minimum}..{maximum}")
    require(all(s.type == "POLY" and s.use_cyclic_u for s in splines),
            "World splines must be closed POLY rings")
    require(builder.EXCLUDE_HIGHLIGHTED_PLATE_FROM_WORLD is True,
            "Highlighted plate exclusion must be enabled by default")
    expected, excluded = source_rings(Path(builder.GEOJSON_100MA_PATH),
                                      builder.WORLD_RADIUS, builder.PLATE_ID)
    actual = Counter(curve_signature([p.co for p in s.points]) for s in splines)
    require(bool(excluded), "Source contains no highlighted rings; exclusion is untested")
    require(actual == expected, "Static world geometry does not match source with Plate 501 excluded")
    root = india.objects.get(builder.ROOT_NAME)
    require(root is not None and root.type == 'EMPTY', "Missing India animation root")
    curves = [o for o in india.objects if o.type == 'CURVE']
    require(bool(curves) and all(o.parent == root for o in curves),
            "Separate Plate 501 curves missing or not parented to animation root")
    _, expected_india = source_rings(Path(builder.GEOJSON_100MA_PATH),
                                     builder.INDIA_RADIUS, builder.PLATE_ID)
    actual_india = Counter(curve_signature([p.co for p in s.points])
                           for o in curves for s in o.data.splines)
    require(actual_india == expected_india, "Animated Plate 501 geometry differs from source")
    require(root.animation_data is not None and root.animation_data.action is not None,
            "Plate 501 root has no animation action")
    require(debug.hide_render and debug.hide_viewport, "Debug references must be hidden")
    require(any(o.name.startswith(builder.REFERENCE_NAME) for o in debug.objects),
            "60 Ma Plate 501 debug references missing")
    require(builder.IMPORT_WORLD_60MA_DEBUG is False, "60 Ma world debug must default to off")
    require(not any(o.name.startswith('World_') for o in debug.all_objects),
            "Unexpected full-world debug geometry")
    require(sum(o.name.startswith('World_100Ma_Coastlines') for o in bpy.data.objects) == 1,
            "Duplicate world coastline objects")
    require((scene.frame_start, scene.frame_end, scene.render.fps) == (1, 600, 24)
            and abs(scene.render.fps_base - 1) < 1e-8, "Timing must be frames 1..600 at 24 fps")
    motion = json.loads(Path(builder.MOTION_JSON_PATH).read_text(encoding='utf-8'))
    samples = {}
    from bpy_extras.object_utils import world_to_camera_view
    camera = scene.camera
    require(camera is not None and camera.type == 'CAMERA', 'Active camera missing')
    require(camera.name in prototype.all_objects, 'Camera must belong to PrototypeA')
    world_matrix = world.matrix_world.copy()
    for frame in (1, 300, 600):
        scene.frame_set(frame)
        bpy.context.view_layer.update()
        globe_projection = [world_to_camera_view(scene, camera, earth.matrix_world @ v.co)
                            for v in earth.data.vertices]
        require(all(0 < p.x < 1 and 0 < p.y < 1 and p.z > 0 for p in globe_projection),
                f'Globe clipped by camera at frame {frame}')
        center = world_to_camera_view(scene, camera, earth.matrix_world.translation)
        require(abs(center.x - 0.5) < 1e-5 and abs(center.y - 0.5) < 1e-5,
                f'Globe off center at frame {frame}')
        if builder.CAMERA_FOLLOW_INDIA:
            india_projection = [world_to_camera_view(scene, camera, obj.matrix_world @ Vector(p.co[:3]))
                                for obj in curves for spline in obj.data.splines for p in spline.points]
            for axis in ('x', 'y'):
                midpoint = (min(getattr(p, axis) for p in india_projection)
                            + max(getattr(p, axis) for p in india_projection)) / 2
                require(abs(midpoint - 0.5) < 0.05, f'India off center at frame {frame}')
        q = root.matrix_world.to_quaternion().normalized()
        record = motion['frames'][frame - 1]
        expected_q = (Quaternion(Vector(record['axis_xyz']).normalized(), record['angle_rad'])
                      if abs(record['angle_rad']) > 1e-12 else Quaternion())
        require(all(math.isfinite(v) for v in q), f"Nonfinite rotation at frame {frame}")
        require(abs(q.dot(expected_q)) > 1 - 1e-6, f"Motion differs from JSON at frame {frame}")
        require(world.matrix_world == world_matrix, "Static world context moves")
        samples[str(frame)] = list(q)
    changed = abs(Quaternion(samples['1']).dot(Quaternion(samples['600']))) < 0.9999
    require(changed, "Plate 501 does not meaningfully move between frames 1 and 600")
    scene.frame_set(1)
    return dict(frame_start=scene.frame_start, frame_end=scene.frame_end, fps=24,
                world_splines=len(splines), world_curve_points=sum(len(s.points) for s in splines),
                excluded_plate501_splines=sum(excluded.values()),
                plate501_excluded_from_world=True, plate501_geometry_objects=len(curves),
                plate501_motion_changed=changed, sampled_quaternions=samples,
                world_60ma_debug_absent=True, camera_globe_fits=True,
                camera_globe_centered=True, camera_follows_india=builder.CAMERA_FOLLOW_INDIA)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--builder', type=Path, default=Path(__file__).with_name('build_prototypeA_scene.py'))
    parser.add_argument('--data-dir', type=Path)
    parser.add_argument('--report', type=Path, default=Path(__file__).resolve().parents[2] /
                        'generated/validation/prototypeA_scene_validation.json')
    parser.add_argument('--min-world-splines', type=int, default=1000)
    parser.add_argument('--max-world-splines', type=int, default=3000)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])
    report = dict(status='FAIL', blender_version=bpy.app.version_string,
                  timestamp_utc=datetime.now(timezone.utc).isoformat(), builder=str(args.builder.resolve()))
    error = None
    print('Prototype A Blender validation\nBlender: ' + bpy.app.version_string, flush=True)
    try:
        require(bpy.app.background, 'Run in a separate background Blender process')
        require(0 < args.min_world_splines <= args.max_world_splines, 'Invalid spline bounds')
        report['builder_sha256'] = hashlib.sha256(args.builder.read_bytes()).hexdigest()
        spec = importlib.util.spec_from_file_location('prototype_a_builder_under_test', args.builder)
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        if args.data_dir:
            for key, filename in [('GEOJSON_100MA_PATH', 'reconstructed_pygplates_100.00Ma.geojson'),
                                  ('GEOJSON_60MA_PATH', 'reconstructed_pygplates_60.00Ma.geojson'),
                                  ('MOTION_JSON_PATH', 'plate501_motion_100Ma_to_60Ma.json')]:
                setattr(builder, key, str(args.data_dir.resolve() / filename))
        report['input_sha256'] = {str(Path(p).resolve()): hashlib.sha256(Path(p).read_bytes()).hexdigest()
                                  for p in (builder.GEOJSON_100MA_PATH, builder.GEOJSON_60MA_PATH,
                                            builder.MOTION_JSON_PATH)}
        # This reset occurs only in the disposable background process, never a UI session.
        bpy.ops.wm.read_factory_settings(use_empty=True)
        sentinel = bpy.data.objects.new('Validation_Unrelated_Object', None)
        bpy.context.scene.collection.objects.link(sentinel)
        sentinel.location = (3, 4, 5)
        builder.build_scene()
        report.update(inspect(builder, args.min_world_splines, args.max_world_splines))
        first = snapshot(builder)
        builder.build_scene()
        second = snapshot(builder)
        require(first == second, 'Rerun changed collection/object names or geometry counts')
        require(sentinel.name in bpy.context.scene.objects and tuple(sentinel.location) == (3, 4, 5),
                'Builder changed an unrelated scene object')
        again = inspect(builder, args.min_world_splines, args.max_world_splines)
        require(all(report[k] == v for k, v in again.items()), 'Rerun changed validation results')
        report.update(status='PASS', rerun_duplicate_check=True,
                      owned_collection_count=len(first['collections']),
                      owned_object_count=len(first['objects']), unrelated_object_preserved=True)
        print(f"World coastline: PASS\nWorld splines: {report['world_splines']}\n"
              f"World curve points: {report['world_curve_points']}\n"
              f"Plate 501 exclusion: PASS ({report['excluded_plate501_splines']} rings)\n"
              'Plate 501 animation: PASS\nFrames: 1–600 @ 24 fps\nRerun safety: PASS')
    except Exception as exc:
        error = exc
        report['error'] = f'{type(exc).__name__}: {exc}'
        print('Failing condition: ' + report['error'], flush=True)
        traceback.print_exc()
    finally:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        temp = args.report.with_suffix('.tmp')
        temp.write_text(json.dumps(report, indent=2, allow_nan=False) + '\n', encoding='utf-8')
        temp.replace(args.report)
        print('Report: ' + str(args.report.resolve()))
        print('RESULT: ' + report['status'], flush=True)
    if error is not None:
        raise RuntimeError('Prototype A validation failed; see report') from error


if __name__ == '__main__':
    main()
