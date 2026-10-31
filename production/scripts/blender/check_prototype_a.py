"""Blender integration checks using existing generated geology, no renders.

blender --background --factory-startup --python-exit-code 1 --python this.py -- DATA_DIR
"""
import json
from pathlib import Path
import sys

import bpy
from mathutils import Quaternion

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prototype_a as pa

data = Path(sys.argv[sys.argv.index('--') + 1])
pa.main(['build', '--data-dir', str(data)])
scene = bpy.context.scene
unrelated = bpy.data.objects.new('UserNotes', None)
scene.collection.objects.link(unrelated)
unrelated.location = (4, 5, 6)

def counts():
    return len(bpy.data.objects), len(bpy.data.actions), len(bpy.data.meshes), len(bpy.data.curves)

before = counts()
pa.main(['build', '--data-dir', str(data)])
assert counts() == before, (before, counts())
assert tuple(unrelated.location) == (4, 5, 6)
root = pa.owned_role('motion_root')
motion = json.loads((data / 'plate501_motion_100Ma_to_60Ma.json').read_text())
for frame in (1, 300, 600):
    scene.frame_set(frame)
    expected = pa.builder.quaternion_from_record(motion['frames'][frame - 1])
    assert abs(root.rotation_quaternion.dot(expected)) > 1 - 1e-6

scene.frame_set(300)
matrices = {o.name: o.matrix_world.copy() for o in root.children}
pa.frame_globe(600)
assert scene.frame_current == 300
for obj in root.children:
    assert obj.matrix_world == matrices[obj.name], obj.name
from bpy_extras.object_utils import world_to_camera_view
earth = pa.owned_role('earth')
projected = [world_to_camera_view(scene, scene.camera, earth.matrix_world @ v.co)
             for v in earth.data.vertices]
assert all(0 < p.x < 1 and 0 < p.y < 1 and p.z > 0 for p in projected)

before = counts()
pa.apply_motion(data / 'plate501_motion_100Ma_to_60Ma.json')
assert counts() == before

# Invalid input must not remove the last good scene.
old_path = pa.builder.GEOJSON_100MA_PATH
pa.builder.GEOJSON_100MA_PATH = data / 'does-not-exist.geojson'
try:
    pa.builder.build_scene()
except FileNotFoundError:
    pass
else:
    raise AssertionError('Missing geology was accepted')
pa.builder.GEOJSON_100MA_PATH = old_path
assert counts() == before

# User additions inside generated collections prevent deletion.
collection = bpy.data.collections[pa.builder.ROOT_COLLECTION_NAME]
collection.objects.link(unrelated)
try:
    pa.build(data)
except ValueError as exc:
    assert 'Unowned data' in str(exc)
else:
    raise AssertionError('User object inside generated collection was deleted')
assert unrelated.name in bpy.data.objects
collection.objects.unlink(unrelated)

# Also refuse shared generated objects, without touching their other collection.
other = bpy.data.collections.new('UserCollection')
scene.collection.children.link(other)
other.objects.link(earth)
try:
    pa.build(data)
except ValueError as exc:
    assert 'linked elsewhere' in str(exc)
else:
    raise AssertionError('Shared generated object was deleted')
other.objects.unlink(earth)
for start, end in [(1, 49), (0, 1), (600, 601), (5, 4)]:
    try:
        pa.benchmark('must-not-be-created', start, end)
    except ValueError:
        pass
    else:
        raise AssertionError('Invalid render range accepted')
print('PASS: rerun counts, unrelated objects, endpoints/midpoint, camera containment and')
print('non-mutation, motion reapply, missing data, ownership/sharing guards, render limits')
