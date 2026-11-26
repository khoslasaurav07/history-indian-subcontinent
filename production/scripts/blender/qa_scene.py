"""Read-only evaluated scene inventory and frame-by-frame regression probes.
Run inside Blender, not stock Python. No render, save, or source modification.
"""
import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parents[3]

def inside(path):
    p = Path(path).resolve()
    if not p.is_relative_to(ROOT):
        raise ValueError("Path outside repository")
    return p

def digest(items):
    return hashlib.sha256(json.dumps(items, separators=(",", ":")).encode()).hexdigest()

def rounded(seq):
    return [round(float(x), 7) for x in seq]

def snapshot(obj, depsgraph):
    """Capture evaluated geometry, assigned materials and common fade controls."""
    ev = obj.evaluated_get(depsgraph)
    row = {"matrix": [rounded(r) for r in ev.matrix_world],
           "hide_render": bool(ev.hide_render),
           "visible_camera": getattr(ev, "visible_camera", None),
           "materials": [], "fade": {}, "mesh": None}
    if ev.type != "MESH":
        return row
    for slot in ev.material_slots:
        mat = slot.material
        row["materials"].append(mat.name if mat else None)
        if mat and mat.node_tree is not None:
            for node in mat.node_tree.nodes:
                if node.type == "VALUE" and "visibility" in node.name.lower():
                    row["fade"][mat.name + "/" + node.name] = round(float(node.outputs[0].default_value), 7)
    mesh = ev.to_mesh()
    try:
        row["mesh"] = {
            "vertices": len(mesh.vertices), "faces": len(mesh.polygons),
            "geometry": digest([rounded(v.co) for v in mesh.vertices]),
            "topology": digest([list(p.vertices) for p in mesh.polygons]),
            "face_materials": digest([p.material_index for p in mesh.polygons]),
            "uv": {uv.name: digest([rounded(d.uv) for d in uv.data]) for uv in mesh.uv_layers},
        }
    finally:
        ev.to_mesh_clear()
    return row

def surface_tree(obj, depsgraph):
    ev = obj.evaluated_get(depsgraph)
    mesh = ev.to_mesh()
    try:
        verts = [ev.matrix_world @ v.co for v in mesh.vertices]
        faces = [list(p.vertices) for p in mesh.polygons]
        return BVHTree.FromPolygons(verts, faces, all_triangles=False) if faces else None
    finally:
        ev.to_mesh_clear()

def inspect(scene, start, end, selected, static, pairs):
    """Selected names are explicit; missing objects and empty contracts are errors."""
    if not selected or end < start or not set(static).issubset(selected):
        raise ValueError("Invalid frame range or object contract")
    if any(a not in selected or b not in selected or a == b for a,b in pairs):
        raise ValueError("Collision pair must name distinct selected objects")
    objects = {n: scene.objects.get(n) for n in selected}
    missing = [n for n,o in objects.items() if o is None]
    if missing:
        raise ValueError("Missing objects: " + ", ".join(missing))
    if any(objects[n].type != "MESH" for pair in pairs for n in pair):
        raise ValueError("Collision pairs must be meshes")
    original = scene.frame_current
    rows, violations, contacts = [], [], []
    baseline = {}
    try:
        for f in range(start, end + 1):
            scene.frame_set(f)
            deps = bpy.context.evaluated_depsgraph_get()
            values = {n: snapshot(o, deps) for n,o in objects.items()}
            if f == start:
                baseline = values
            for n in static:
                changed = [k for k in values[n] if values[n][k] != baseline[n][k]]
                if changed:
                    violations.append({"frame": f, "object": n, "fields": changed})
            trees = {n: surface_tree(objects[n], deps) for n in {n for pair in pairs for n in pair}}
            for a,b in pairs:
                if trees[a] is not None and trees[b] is not None:
                    count = len(trees[a].overlap(trees[b]))
                    if count:
                        contacts.append({"frame": f, "objects": [a,b], "surface_pairs": count})
            rows.append({"frame": f, "objects": values})
    finally:
        scene.frame_set(original)
    return {"frames": [start,end], "count": len(rows), "static_contract": static,
            "pair_contract": pairs, "static_changes": violations,
            "surface_contact_candidates": contacts, "samples": rows,
            "limitations": ["Baseline consistency is not proof of correct material/geometry.",
            "BVH contact is a candidate, not penetration proof; touching surfaces may be intended, containment and between-frame contacts may be missed.",
            "Visibility flags and named fade controls do not certify rendered visibility or texture correctness."]}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--output", required=True)
    p.add_argument("--contract", help="JSON with objects, static, collision_pairs, start, end")
    p.add_argument("--inventory", action="store_true")
    a = p.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    output = inside(a.output)
    if output.exists():
        raise FileExistsError(output)
    if not bpy.data.filepath:
        raise ValueError("Open a saved source blend first")
    source = inside(bpy.data.filepath)
    scene = bpy.context.scene
    if a.inventory == bool(a.contract):
        p.error("Choose exactly one of --inventory or --contract")
    if a.inventory:
        result = {"objects": [{"name": o.name, "type": o.type,
                   "materials": [s.material.name if s.material else None for s in o.material_slots]}
                  for o in scene.objects], "frame_range": [scene.frame_start, scene.frame_end]}
    else:
        c = json.loads(inside(a.contract).read_text(encoding="utf-8"))
        start, end = int(c["start"]), int(c["end"])
        if not scene.frame_start <= start <= end <= scene.frame_end:
            raise ValueError("Contract outside scene frame range")
        result = inspect(scene, start, end, c["objects"], c["static"], c["collision_pairs"])
    result["source"] = str(source.relative_to(ROOT))
    with source.open("rb") as f:
        result["source_sha256"] = hashlib.file_digest(f, "sha256").hexdigest()
    result["blender_version"] = bpy.app.version_string
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as f:
        json.dump(result, f, indent=2, allow_nan=False)
    print(json.dumps({"output": str(output), "static_changes": len(result.get("static_changes", [])),
                      "contact_candidates": len(result.get("surface_contact_candidates", []))}))

if __name__ == "__main__":
    main()
