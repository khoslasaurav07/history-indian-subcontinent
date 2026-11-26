"""Disposable in-memory Blender fixture; no save/render/files."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bpy
from mathutils import Vector
from qa_reveal import run, material_state, policy_issues, reocclusion_candidates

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
    print("QA_REVEAL_FIXTURE_PASS: material dependency, visible-hidden-visible, camera-size control")

if __name__=="__main__":
    main()
