"""Run in disposable unsaved Blender startup scene; no render or filesystem write."""
import sys
from pathlib import Path
import bpy
sys.path.insert(0, str(Path(__file__).resolve().parent))
from qa_scene import inspect, snapshot

def cube(name, location):
    bpy.ops.mesh.primitive_cube_add(size=2, location=location)
    obj = bpy.context.object
    obj.name = name
    if obj.name != name:
        raise AssertionError("Run in fresh Blender startup, not production scene")
    return obj

def main():
    if bpy.data.filepath:
        raise RuntimeError("Refusing fixture in saved production scene")
    scene = bpy.context.scene
    a = cube("QA_fixture_fixed", (0,0,0))
    b = cube("QA_fixture_moving", (5,0,0))
    m = bpy.data.materials.new("QA_fixture_brick")
    a.data.materials.append(m)
    scene.frame_set(1)
    a.keyframe_insert("location", frame=1)
    b.keyframe_insert("location", frame=1)
    a.location.y = 0.25
    b.location.x = 0.75
    a.keyframe_insert("location", frame=2)
    b.keyframe_insert("location", frame=2)
    out = inspect(scene, 1, 2, [a.name,b.name], [a.name], [[a.name,b.name]])
    assert out["count"] == 2
    assert any(v["object"] == a.name and v["frame"] == 2 and "matrix" in v["fields"] for v in out["static_changes"])
    assert not any(v["frame"] == 1 for v in out["surface_contact_candidates"])
    assert any(v["frame"] == 2 for v in out["surface_contact_candidates"])
    deps = bpy.context.evaluated_depsgraph_get()
    before = snapshot(a, deps)
    a.data.materials[0] = bpy.data.materials.new("QA_fixture_cover")
    bpy.context.view_layer.update()
    after = snapshot(a, bpy.context.evaluated_depsgraph_get())
    assert before["materials"] != after["materials"]
    clean = inspect(scene, 1, 1, [a.name,b.name], [a.name], [[a.name,b.name]])
    assert not clean["static_changes"] and not clean["surface_contact_candidates"]
    print("QA_SCENE_FIXTURE_PASS: static transform, material identity, clean and contact candidates")

if __name__ == "__main__":
    main()
