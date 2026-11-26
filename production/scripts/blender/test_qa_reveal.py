"""Disposable in-memory Blender fixture; no save/render/files."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bpy
from mathutils import Vector
from qa_reveal import run, material_state, policy_issues, reocclusion_candidates, coverage_summary, coverage_status, opaque_index, front_object

def cube(name, location, scale):
    bpy.ops.mesh.primitive_cube_add(size=2,location=location)
    obj=bpy.context.object
    obj.name=name
    obj.scale=scale
    return obj

def main():
    if bpy.data.filepath:
        raise RuntimeError("Refusing fixture in a saved blend")
    scene=bpy.context.scene
    target=cube("QA2_brick",(0,0,0),(0.5,0.5,0.5))
    blocker=cube("QA2_cover",(3,0,2),(0.7,0.7,0.15))
    # Move stock objects out of the ray path in this unsaved fixture only.
    for obj in scene.objects:
        if obj.type == "MESH" and obj not in (target,blocker):
            obj.location=(100,100,100)
    bpy.ops.object.camera_add(location=(0,0,8))
    cam=bpy.context.object
    cam.rotation_euler=(0,0,0)  # local -Z points down at target
    cam.data.type="ORTHO"
    cam.data.ortho_scale=5
    scene.camera=cam
    scene.render.resolution_x=200
    scene.render.resolution_y=200
    scene.render.resolution_percentage=100
    scene.render.use_border=False
    for f,x in [(1,3),(2,0),(3,3)]:
        blocker.location.x=x
        blocker.keyframe_insert(data_path="location",frame=f)
    mat=bpy.data.materials.new("QA2_wrong_plate")
    # Blender 5.2 creates a node tree; use legacy setter only if needed.
    if mat.node_tree is None:
        mat.use_nodes=True
    tree=mat.node_tree
    tex=tree.nodes.new("ShaderNodeTexImage")
    tex.image=bpy.data.images.new("QA2_covered.png",2,2)
    tex.image.filepath="//QA2_covered.png"
    bsdf=next((n for n in tree.nodes if n.type=="BSDF_PRINCIPLED"),None) or tree.nodes.new("ShaderNodeBsdfPrincipled")
    output=next((n for n in tree.nodes if n.type=="OUTPUT_MATERIAL"),None) or tree.nodes.new("ShaderNodeOutputMaterial")
    tree.links.new(bsdf.outputs["BSDF"],output.inputs["Surface"])
    tree.links.new(tex.outputs["Color"],bsdf.inputs["Base Color"])
    target.data.materials.append(mat)
    contract={"start":1,"end":3,
        "material_rules":[{"object":target.name,"start":1,"end":3,"forbidden_images":["QA2_covered.png"]}],
        "visibility_rules":[{"object":target.name,"start":1,"end":3,"blockers":[blocker.name],"pixel_step":4}]}
    out=run(scene,contract)
    assert len(out["material_findings"])==3, out["material_findings"]
    visibility=out["visibility"][0]
    assert visibility["samples"][0]["visible"]>0, visibility
    assert any(r["frame"]==2 for r in visibility["candidates"]), visibility
    assert visibility["samples"][2]["visible"]>0, visibility
    # Positive and negative policy controls, plus camera-size invariance.
    state=material_state(target,bpy.context.evaluated_depsgraph_get())
    assert not policy_issues(state,{"required_images":["QA2_covered.png"]})
    assert policy_issues(state,{"required_images":["missing.png"]})
    rows=[{"frame":1,"eligible":10,"visible":10,"blocked":{},"unresolved":0},
          {"frame":2,"eligible":3,"visible":3,"blocked":{},"unresolved":0}]
    assert not reocclusion_candidates(rows)
    # Actual V11 report ray counts (not a substitute for full preserved-scene replay).
    def ray_row(f, eligible, visible, blocked, other=0, unresolved=0):
        return {"frame":f,"eligible":eligible,"visible":visible,
                "blocked":{"cover":blocked} if blocked else {},
                "other":other,"unresolved":unresolved}
    saturated=[ray_row(76,198,10,188),ray_row(77,208,5,203),
               ray_row(80,246,12,234),ray_row(81,260,3,257)]
    hits=reocclusion_candidates(saturated)
    assert any(h["frame"]==81 for h in hits), hits
    assert any(h["frame"]==77 for h in hits), hits
    # Camera-size changes at constant fractions, no increase in named blocker,
    # and subthreshold gain must not generate an occlusion candidate.
    assert not reocclusion_candidates([ray_row(1,200,10,190),ray_row(2,400,20,380)])
    assert not reocclusion_candidates([ray_row(1,200,10,180,10),ray_row(2,200,3,180,17)])
    assert not reocclusion_candidates([ray_row(1,1000,50,950),ray_row(2,1000,10,951,39)])
    # A loss below the configured relative-drop threshold remains a non-hit.
    assert not reocclusion_candidates([ray_row(1,200,10,190),ray_row(2,200,7,193)])
    # Unresolved rays and below-minimum visible support cannot seed a peak.
    assert not reocclusion_candidates([ray_row(1,200,1,199),ray_row(2,200,0,200)])
    assert not reocclusion_candidates([ray_row(1,200,10,190),ray_row(2,200,0,199,unresolved=1)])
    # Coplanar / near-coplanar fixture: cover top equals or narrowly precedes
    # target top. The faded cover must not cause an epsilon step past target.
    fade = bpy.data.materials.new("QA22_fade")
    if fade.node_tree is None:
        fade.use_nodes = True
    control = fade.node_tree.nodes.new("ShaderNodeValue")
    control.name = "QA22_visibility"
    control.outputs[0].default_value = 0.25
    blocker.data.materials.append(fade)
    scene.frame_set(1)
    # Bypass existing animation by setting frame 1 then updating location.
    blocker.location.x = 0
    blocker.scale = (0.7, 0.7, 0.15)
    for gap in (0.0, 1e-7, 1e-6, 1e-5):
        blocker.location.z = 0.5 - 0.15 + gap
        bpy.context.view_layer.update()
        deps = bpy.context.evaluated_depsgraph_get()
        cache = {}
        tree, owners = opaque_index(deps, cache, 0.5)
        origin, direction = Vector((0,0,8)), Vector((0,0,-1))
        _, _, face, _ = tree.ray_cast(origin, direction, 8)
        assert owners[face] == target.name, (gap, owners[face])
        assert cache[blocker.name] is False
        assert front_object(scene,deps,origin,direction,8,{},0.5) == target.name, gap
    # Restore opaque blocker at a clear positive separation.
    control.outputs[0].default_value = 1.0
    blocker.location.z = 0.7
    bpy.context.view_layer.update()
    deps = bpy.context.evaluated_depsgraph_get()
    assert front_object(scene,deps,origin,direction,8,{},0.5) == blocker.name

    # Coverage classifications and failure-safe summary, independent of renderer.
    rule = {"start":1,"end":4,"min_hits":2,"expected_offscreen_ranges":[[1,1]]}
    good = lambda f: {"frame":f,"eligible":10,"unresolved":0,"coverage":"sampled"}
    off = {"frame":1,"eligible":0,"unresolved":0,"coverage":"offscreen"}
    bad = {"frame":3,"eligible":10,"unresolved":1,"coverage":"sampled"}
    summary = coverage_summary([off,good(2),bad,good(4)],rule)
    assert summary["measurable_frames"] == 2 and summary["unresolved_rays"] == 1
    assert summary["expected_offscreen_frames"] == 1 and not summary["complete"]
    assert coverage_status(summary,[]) == "PARTIAL_COVERAGE_INCONCLUSIVE"
    assert coverage_status(summary,[{"frame":2}]) == "CANDIDATES"
    assert coverage_summary([off,good(2),good(3),good(4)],rule)["complete"]
    assert coverage_summary([off,good(2),good(3)],rule)["missing_frames"] == 1
    assert coverage_summary([off,good(2),{"frame":3,"eligible":1,"unresolved":0,
           "coverage":"sampled"},good(4)],rule)["insufficient_sample_frames"] == 1
    assert coverage_summary([off,good(2),{**off,"frame":3},good(4)],rule)["unexpected_offscreen_frames"] == 1
    print("QA_REVEAL_FIXTURE_PASS: material dependency, visible-hidden-visible, camera-size control, saturation, negative controls, coplanar fixtures and coverage classification")

if __name__=="__main__":
    main()
