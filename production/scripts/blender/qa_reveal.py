"""Camera-space and texture-policy regression checks for explanatory reveals.
Read-only Blender utility. No render, save, or modification of source assets.
"""
import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from qa_scene import inside


def source_images(material):
    """Conservative upstream dependency inventory, not a shader evaluator.
    Groups are inspected conservatively (including inactive internal branches).
    """
    tree = getattr(material, "node_tree", None)
    if tree is None:
        return set()
    found, seen, groups = set(), set(), set()

    def visit(node):
        ident = node.as_pointer()
        if ident in seen:
            return
        seen.add(ident)
        image = getattr(node, "image", None)
        if image:
            path = image.filepath.replace("\\", "/").rsplit("/", 1)[-1]
            found.add(path or image.name)
        if node.type == "GROUP" and node.node_tree:
            ptr = node.node_tree.as_pointer()
            if ptr not in groups:
                groups.add(ptr)
                for child in node.node_tree.nodes:
                    visit(child)
        for sock in node.inputs:
            for link in sock.links:
                visit(link.from_node)

    for node in tree.nodes:
        if node.type == "OUTPUT_MATERIAL" and node.is_active_output:
            visit(node)
    return found


def material_state(obj, deps):
    ev = obj.evaluated_get(deps)
    mesh = ev.to_mesh()
    try:
        indices = sorted({p.material_index for p in mesh.polygons})
        names, images = set(), set()
        missing = []
        for i in indices:
            mat = ev.material_slots[i].material if i < len(ev.material_slots) else None
            if mat is None:
                missing.append(i)
                continue
            names.add(mat.name)
            images.update(source_images(mat))
        return {"materials": sorted(names), "images": sorted(images),
                "missing_slots": missing, "face_count": len(mesh.polygons)}
    finally:
        ev.to_mesh_clear()


def policy_issues(state, rule):
    issues = []
    for field, key in (("materials", "required_materials"), ("images", "required_images")):
        missing = sorted(set(rule.get(key, [])) - set(state[field]))
        if missing:
            issues.append({"kind": key, "values": missing})
    for field, key in (("materials", "forbidden_materials"), ("images", "forbidden_images")):
        present = sorted(set(rule.get(key, [])) & set(state[field]))
        if present:
            issues.append({"kind": key, "values": present})
    if state["missing_slots"] or state["face_count"] == 0:
        issues.append({"kind": "missing_material_or_faces", "values": state["missing_slots"]})
    return issues


def target_surface(obj, deps):
    ev = obj.evaluated_get(deps)
    mesh = ev.to_mesh()
    try:
        verts = [ev.matrix_world @ v.co for v in mesh.vertices]
        faces = [list(p.vertices) for p in mesh.polygons]
        if not faces:
            raise ValueError("Visibility target has no faces: " + obj.name)
        return BVHTree.FromPolygons(verts, faces, all_triangles=False), verts
    finally:
        ev.to_mesh_clear()


def opaque_proxy(obj, deps, threshold):
    """Contract-specific approximation for V5_visibility-style fades.
    Multiple material slots are conservative: any opaque/unknown slot blocks.
    """
    ev = obj.evaluated_get(deps)
    if ev.hide_render or getattr(ev, "visible_camera", True) is False:
        return False
    values = []
    for slot in ev.material_slots:
        mat = slot.material
        tree = getattr(mat, "node_tree", None)
        controls = [float(n.outputs[0].default_value) for n in tree.nodes
                    if n.type == "VALUE" and "visibility" in n.name.lower()] if tree else []
        values.append(max(controls) if controls else 1.0)
    return (max(values) if values else 1.0) >= threshold


def camera_ray(camera, scene, x, y, width, height, frame):
    # view_frame gives camera-local corners including lens shift and aspect.
    x0, x1, y0, y1, z = frame
    p = Vector((x0+(x1-x0)*(x+0.5)/width, y0+(y1-y0)*(y+0.5)/height, z))
    matrix = camera.matrix_world.normalized()
    rotation = matrix.to_3x3()
    if camera.data.type == "PERSP":
        local = p.normalized()
        direction = (rotation @ local).normalized()
        origin = matrix.translation + direction * (camera.data.clip_start / -local.z)
        distance = (camera.data.clip_end-camera.data.clip_start) / -local.z
    elif camera.data.type == "ORTHO":
        direction = (rotation @ Vector((0,0,-1))).normalized()
        origin = matrix @ Vector((p.x,p.y,-camera.data.clip_start))
        distance = camera.data.clip_end-camera.data.clip_start
    else:
        raise ValueError("Unsupported camera projection: " + camera.data.type)
    return origin, direction, distance


def opaque_surface(deps, threshold):
    """Frame-local evaluated world BVH. Faded objects never enter traversal.
    Includes evaluated instances; never changes scene visibility or ray origins.
    Unknown material controls remain conservatively opaque.
    """
    vertices, faces, owners = [], [], []
    for instance in deps.object_instances:
        obj = instance.object
        if obj.type != "MESH" or not instance.show_self or not opaque_proxy(obj, deps, threshold):
            continue
        mesh = obj.to_mesh()
        try:
            offset = len(vertices)
            vertices.extend(instance.matrix_world @ v.co for v in mesh.vertices)
            for polygon in mesh.polygons:
                faces.append([offset + i for i in polygon.vertices])
                owners.append(obj.original.name)
        finally:
            obj.to_mesh_clear()
    return (BVHTree.FromPolygons(vertices, faces, all_triangles=False) if faces else None, owners)


def front_object(scene, deps, origin, direction, distance, opacity, threshold):
    # Cache belongs to one evaluated frame and one opacity threshold.
    if "surface" not in opacity:
        opacity["surface"] = opaque_surface(deps, threshold)
    tree, owners = opacity["surface"]
    if tree is None:
        return None
    point, normal, index, depth = tree.ray_cast(origin, direction, distance)
    return owners[index] if point is not None else None


def visibility_sample(scene, deps, camera, target, blockers, step, threshold, opacity):
    if scene.render.use_border:
        raise ValueError("Render border unsupported; use uncropped diagnostic camera")
    if camera.data.type not in {"PERSP","ORTHO"}:
        raise ValueError("Unsupported camera type")
    tree, verts = target_surface(target, deps)
    projected = [world_to_camera_view(scene, camera, v) for v in verts]
    if any(p.z <= camera.data.clip_start for p in projected):
        return {"eligible":0,"visible":0,"blocked":{},"other":0,"unresolved":0,
                "coverage":"near_plane_or_behind"}
    width = max(1, int(scene.render.resolution_x*scene.render.resolution_percentage/100))
    height = max(1, int(scene.render.resolution_y*scene.render.resolution_percentage/100))
    bounds = [min(p.x for p in projected), max(p.x for p in projected),
              min(p.y for p in projected), max(p.y for p in projected)]
    left = max(0, math.floor(bounds[0]*width))
    right = min(width-1, math.ceil(bounds[1]*width))
    bottom = max(0, math.floor(bounds[2]*height))
    top = min(height-1, math.ceil(bounds[3]*height))
    corners = camera.data.view_frame(scene=scene)
    frame = (min(v.x for v in corners),max(v.x for v in corners),
             min(v.y for v in corners),max(v.y for v in corners),corners[0].z)
    counts = Counter()
    eligible = visible = other = unresolved = 0
    # Global pixel grid; no rescaling of the target box between frames.
    for y in range(((bottom+step-1)//step)*step, top+1, step):
        for x in range(((left+step-1)//step)*step, right+1, step):
            origin, direction, distance = camera_ray(camera, scene, x, y, width, height, frame)
            point, _, _, depth = tree.ray_cast(origin, direction, distance)
            if point is None:
                continue
            eligible += 1
            front = front_object(scene, deps, origin, direction, min(distance,depth+0.0001), opacity, threshold)
            if front == target.name:
                visible += 1
            elif front in blockers:
                counts[front] += 1
            elif front is None or front == "__unresolved__":
                unresolved += 1
            else:
                other += 1
    offscreen = bounds[1] < 0 or bounds[0] > 1 or bounds[3] < 0 or bounds[2] > 1
    coverage = "sampled" if eligible else "offscreen" if offscreen else "insufficient_samples"
    return {"eligible":eligible,"visible":visible,"blocked":dict(counts),"other":other,
            "unresolved":unresolved,"coverage":coverage}


def reocclusion_candidates(samples, min_hits=2, drop=0.5, blocker_gain=0.15):
    """Compare target-normalized visible fraction, not raw projected size.
    Keep best prior view; report only losses with increased named blocker hits.
    """
    if min_hits < 1 or not 0 < drop <= 1 or not 0 < blocker_gain <= 1:
        raise ValueError("Invalid visibility decision thresholds")
    peak = None
    findings = []
    for row in samples:
        total = row["eligible"]
        if total < min_hits or row["unresolved"]:
            continue
        visible = row["visible"]/total
        blocked = sum(row["blocked"].values())/total
        if peak is not None and row["blocked"] and sum(row["blocked"].values()) >= min_hits:
            # A fixed percentage-point gain is impossible near saturation.
            # Express named-blocker gain relative to the remaining unblocked
            # portion at the prior visible peak; still require a strict increase.
            remaining = max(0.0, 1.0-peak["blocked_fraction"])
            gain = blocked-peak["blocked_fraction"]
            required_gain = blocker_gain*remaining
            if (visible <= peak["visible_fraction"]*(1-drop)
                    and remaining > 0 and gain > 0
                    and gain >= required_gain):
                findings.append({"frame":row["frame"],"prior_frame":peak["frame"],
                                 "prior_visible_fraction":peak["visible_fraction"],
                                 "visible_fraction":visible,"blockers":row["blocked"],
                                 "prior_blocked_fraction":peak["blocked_fraction"],
                                 "blocked_fraction":blocked,
                                 "blocker_gain_fraction_of_remaining":gain/remaining,
                                 "required_blocker_gain_fraction":blocker_gain,
                                 "eligible":total})
        if row["visible"] >= min_hits and (peak is None or visible > peak["visible_fraction"]):
            peak = {"frame":row["frame"],"visible_fraction":visible,"blocked_fraction":blocked}
    return findings


def coverage_summary(rows, rule, findings):
    """Required frames are fail-closed; offscreen exemptions must be explicit."""
    expected = set(range(rule["start"], rule["end"] + 1))
    exempt = set(rule.get("expected_offscreen_frames", []))
    if not exempt <= expected:
        raise ValueError("Offscreen exemption outside rule")
    counts = Counter()
    seen = set()
    for row in rows:
        frame = row["frame"]
        if frame not in expected or frame in seen:
            raise ValueError("Unexpected or duplicate sample frame")
        seen.add(frame)
        if row["unresolved"]:
            kind = "unresolved"
        elif row.get("coverage") == "offscreen" and frame in exempt:
            kind = "expected_offscreen"
        elif frame in exempt:
            kind = "offscreen_expectation_mismatch"
        elif row.get("coverage") == "offscreen":
            kind = "unexpected_offscreen"
        elif row["eligible"] < int(rule.get("min_hits", 2)):
            kind = "insufficient_samples"
        else:
            kind = "measurable"
        row["coverage_class"] = kind
        counts[kind] += 1
    counts["missing_frames"] = len(expected - seen)
    required = len(expected - exempt)
    complete = (counts["measurable"] == required and
                counts["expected_offscreen"] == len(exempt) and not counts["missing_frames"])
    status = ("PARTIAL_COVERAGE_INCONCLUSIVE" if not complete else
              "INCONCLUSIVE_NO_REQUIRED_SAMPLES" if not required else
              "CANDIDATES" if findings else "NO_CANDIDATES_IN_SAMPLES")
    return {"status": status, "coverage_complete": complete,
            "required_frames": required, "total_rule_frames": len(expected),
            "measurable_frames": counts["measurable"],
            "coverage_counts": dict(counts),
            "unresolved_rays": sum(r["unresolved"] for r in rows),
            "candidate_status": "CANDIDATES" if findings else "NO_CANDIDATES_IN_SAMPLES"}


def run(scene, contract):
    start, end = contract["start"], contract["end"]
    if not scene.frame_start <= start <= end <= scene.frame_end:
        raise ValueError("Invalid timeline range")
    material_rules = contract.get("material_rules", [])
    visibility_rules = contract.get("visibility_rules", [])
    if not material_rules and not visibility_rules:
        raise ValueError("Empty contract")
    names = set()
    for rule in material_rules + visibility_rules:
        if not start <= rule["start"] <= rule["end"] <= end:
            raise ValueError("Rule outside contract frame range")
        names.add(rule["object"])
    for rule in visibility_rules:
        names.update(rule["blockers"])
        if not rule["blockers"] or rule["object"] in rule["blockers"]:
            raise ValueError("Explicit distinct blockers required")
    for name in names:
        if name not in scene.objects or scene.objects[name].type != "MESH":
            raise ValueError("Missing mesh: " + name)
    material_rows, material_findings = [], []
    visibility_rows = [[] for _ in visibility_rules]
    original = scene.frame_current
    subframe = scene.frame_subframe
    try:
        for f in range(start,end+1):
            scene.frame_set(f)
            deps = bpy.context.evaluated_depsgraph_get()
            for rule in material_rules:
                if rule["start"] <= f <= rule["end"]:
                    state = material_state(scene.objects[rule["object"]], deps)
                    row = {"frame":f,"object":rule["object"],**state}
                    material_rows.append(row)
                    for issue in policy_issues(state,rule):
                        material_findings.append({**row,**issue})
            camera = scene.camera.evaluated_get(deps) if scene.camera else None
            opacity_caches = {}
            for i,rule in enumerate(visibility_rules):
                if not rule["start"] <= f <= rule["end"]:
                    continue
                if camera is None:
                    raise ValueError("No active camera")
                step = int(rule.get("pixel_step",2))
                threshold = float(rule.get("opaque_threshold",0.5))
                if not 1 <= step <= 16 or not 0 < threshold <= 1:
                    raise ValueError("Invalid sample parameters")
                sample = visibility_sample(scene,deps,camera,scene.objects[rule["object"]],
                    set(rule["blockers"]),step,threshold,opacity_caches.setdefault(threshold,{}))
                visibility_rows[i].append({"frame":f,**sample})
    finally:
        scene.frame_set(original,subframe=subframe)
    results = []
    for rule,rows in zip(visibility_rules,visibility_rows):
        findings = reocclusion_candidates(rows,int(rule.get("min_hits",2)),
            float(rule.get("relative_drop",0.5)),float(rule.get("blocker_gain",0.15)))
        coverage = coverage_summary(rows, rule, findings)
        results.append({"object":rule["object"],"rule":rule,"samples":rows,
                        "candidates":findings, **coverage})
    return {"frames":[start,end],"visibility_decision_version":"remaining-unblocked-v2",
            "ray_traversal_version":"opaque-bvh-v1",
            "coverage_version":"required-frames-v1",
            "coverage_complete":all(r["coverage_complete"] for r in results),
            "material_samples":material_rows,"material_findings":material_findings,
            "visibility":results,"limitations":[
            "Ray visibility is a geometric opacity proxy, not rendered alpha, shadows, reflections or final pixels.",
            "Subpixel targets, near-plane intersections, render-only modifiers/collection exclusions and arbitrary shaders may differ; verify actual renders.",
            "Only named targets/blockers and rule windows are evaluated; absence of findings is not acceptance.",
            "Material dependencies conservatively include linked but inactive branches, including groups; mixed/masked textures require rendered or shader proof.",
            "Target-normalized sampling reduces camera-size bias but does not certify visibility under changing silhouette."]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--contract",required=True)
    p.add_argument("--output",required=True)
    args = p.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    if not bpy.data.filepath:
        raise ValueError("Open saved source scene")
    source = inside(bpy.data.filepath)
    output = inside(args.output)
    if output.exists():
        raise FileExistsError(output)
    contract_file = inside(args.contract)
    contract = json.loads(contract_file.read_text(encoding="utf-8"))
    result = run(bpy.context.scene,contract)
    with source.open("rb") as f:
        result["source_sha256"] = hashlib.file_digest(f,"sha256").hexdigest()
    result.update({"source":str(source),"contract":str(contract_file),
                   "contract_sha256":hashlib.sha256(contract_file.read_bytes()).hexdigest(),
                   "blender_version":bpy.app.version_string})
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open("x",encoding="utf-8") as f:
        json.dump(result,f,indent=2,allow_nan=False)
    print(json.dumps({"report":str(output),"material_findings":len(result["material_findings"]),
                      "visibility_candidates":sum(len(x["candidates"]) for x in result["visibility"]),
                      "coverage_complete":result["coverage_complete"],
                      "coverage":[{k:r[k] for k in ("object","status","required_frames",
                          "measurable_frames","unresolved_rays","candidate_status","coverage_counts")} for r in result["visibility"]]}))

    if not result["coverage_complete"] or any(r["status"] == "INCONCLUSIVE_NO_REQUIRED_SAMPLES" for r in result["visibility"]):
        raise SystemExit(2)

if __name__ == "__main__":
    main()
