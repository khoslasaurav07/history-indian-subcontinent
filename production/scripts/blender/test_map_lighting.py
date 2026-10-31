"""Run with the lit blend loaded in background; three small Eevee PNGs only."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import sys
import time
import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from map_lighting import setup_map_lighting, validate_map_lighting


def geometry_digest():
    digest = hashlib.sha256()
    for obj in sorted(bpy.context.scene.objects, key=lambda o: o.name):
        if obj.type not in ('CURVE', 'MESH'):
            continue
        digest.update(obj.name.encode())
        coords = ([v.co for v in obj.data.vertices] if obj.type == 'MESH' else
                  [p.co for s in obj.data.splines for p in s.points])
        for co in coords:
            digest.update(struct.pack('<' + 'f' * len(co), *co))
    return digest.hexdigest()


def animation_snapshot():
    scene = bpy.context.scene
    original_frame = scene.frame_current
    result = {}
    for frame in (1, 300, 600):
        scene.frame_set(frame)
        result[frame] = {o.name: [list(row) for row in o.matrix_world]
                         for o in scene.objects if o.type != 'LIGHT'}
    scene.frame_set(original_frame)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--baseline', type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index('--') + 1:])
    lit_file = bpy.data.filepath
    geometry, motion = geometry_digest(), animation_snapshot()
    bpy.ops.wm.open_mainfile(filepath=str(args.baseline.resolve()))
    assert geometry_digest() == geometry, 'Geometry differs from unlit build'
    assert animation_snapshot() == motion, 'Camera or animation differs from unlit build'
    bpy.ops.wm.open_mainfile(filepath=lit_file)
    scene = bpy.context.scene
    # A user light and unassigned World must survive both helper invocations.
    user_world = bpy.data.worlds.new('UserWorld_Preserve')
    user_light = bpy.data.objects.new('UserLight_Preserve', bpy.data.lights.new('UserLight', 'POINT'))
    user_light.data.energy = 0
    scene.collection.objects.link(user_light)
    before = (len(bpy.data.objects), len(bpy.data.worlds), len(bpy.data.lights))
    for _ in range(2):
        setup_map_lighting(scene)
        validate_map_lighting(scene)
    assert before == (len(bpy.data.objects), len(bpy.data.worlds), len(bpy.data.lights))
    assert user_world.name in bpy.data.worlds and user_light.name in scene.objects
    assert geometry_digest() == geometry and animation_snapshot() == motion
    assert scene.render.resolution_x == 1920 and scene.render.resolution_y == 1080
    assert scene.render.fps == 24 and (scene.frame_start, scene.frame_end) == (1, 600)
    assert scene.camera.name == 'PrototypeA_IndiaCamera'
    assert scene.render.engine == 'BLENDER_EEVEE' and scene.eevee.taa_render_samples == 64
    args.output.mkdir(parents=True, exist_ok=True)
    scene.render.resolution_x, scene.render.resolution_y = 640, 360
    scene.render.image_settings.file_format = 'PNG'
    records = []
    for frame in (1, 300, 600):
        scene.frame_set(frame)
        path = args.output / f'frame_{frame:04d}.png'
        scene.render.filepath = str(path.resolve())
        started = time.perf_counter()
        result = bpy.ops.render.render(write_still=True)
        seconds = time.perf_counter() - started
        assert 'FINISHED' in result and path.stat().st_size > 0
        image = bpy.data.images.load(str(path.resolve()), check_existing=False)
        pixels = list(image.pixels[:])
        width, height = image.size
        quadrants = [[] for _ in range(4)]
        for y in range(0, height, 3):
            for x in range(0, width, 3):
                dx, dy = x - width / 2, y - height / 2
                if dx * dx + dy * dy < (0.34 * height) ** 2:
                    i = 4 * (y * width + x)
                    luminance = sum(a * b for a, b in zip(pixels[i:i+3], (0.2126, 0.7152, 0.0722)))
                    quadrants[(2 if dy > 0 else 0) + (1 if dx > 0 else 0)].append(luminance)
        means = [sum(q) / len(q) for q in quadrants]
        assert min(means) > 0.02, f'Near-black globe quadrant: {means}'
        records.append(dict(frame=frame, seconds=seconds, bytes=path.stat().st_size,
                            globe_quadrant_mean_luminance=means))
        bpy.data.images.remove(image)
    # Do not save temporary smoke-test resolution or sentinel objects to the blend.
    report = dict(status='PASS', geometry_unchanged=True, sampled_animation_and_camera_unchanged=True,
                  lighting_rerun_counts_stable=True, unrelated_lights_worlds_preserved=True,
                  render_resolution=[640, 360], saved_blend_resolution=[1920, 1080], renders=records)
    (args.output / 'lighting_smoke_test.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
