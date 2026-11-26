"""Unsaved synthetic controls for coplanar traversal and fail-closed coverage."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import bpy
from mathutils import Vector
from qa_reveal import front_object, coverage_summary, run
from test_qa_reveal import cube

def main():
    assert not bpy.data.filepath
    scene = bpy.context.scene
    for obj in scene.objects:
        if obj.type == "MESH":
            obj.location = (100,100,100)
    target = cube("QA22_target", (0,0,0), (1,1,0.5))
    cover = cube("QA22_cover", (0,0,0), (1,1,0.5))
    material = bpy.data.materials.new("QA22_fade")
    if material.node_tree is None:
        material.use_nodes = True
    control = material.node_tree.nodes.new("ShaderNodeValue")
    control.name = "QA22_visibility"
    cover.data.materials.append(material)
    trials = 0
    for scale in (0.01,1,100):
        for gap in (-1e-6,0,1e-8,1e-6,1e-4):
            for alpha in (0,0.49,1):
                target.scale = (scale,scale,0.5*scale)
                cover.scale = target.scale
                cover.location.z = gap
                control.outputs[0].default_value = alpha
                bpy.context.view_layer.update()
                deps = bpy.context.evaluated_depsgraph_get()
                origin = Vector((0,0,8*scale))
                hit = front_object(scene,deps,origin,Vector((0,0,-1)),20*scale,{},0.5)
                if alpha < 0.5:
                    assert hit == target.name, (scale,gap,alpha,hit)
                elif gap > 1e-6:
                    assert hit == cover.name, (scale,gap,alpha,hit)
                trials += 1
    rule = {"start":1,"end":2,"min_hits":2}
    def row(frame, n=10, unresolved=0, coverage="sampled"):
        return {"frame":frame,"eligible":n,"visible":n,"blocked":{},
                "unresolved":unresolved,"coverage":coverage}
    assert coverage_summary([row(1),row(2)],rule,[])["coverage_complete"]
    for rows in ([row(1)], [row(1),row(2,unresolved=1)],
                 [row(1),row(2,n=1)], [row(1),row(2,n=0,coverage="offscreen")]):
        for findings in ([],[{"frame":1}]):
            result = coverage_summary(rows,rule,findings)
            assert result["status"] == "PARTIAL_COVERAGE_INCONCLUSIVE", result
            assert not result["coverage_complete"]
            assert result["candidate_status"] == ("CANDIDATES" if findings else "NO_CANDIDATES_IN_SAMPLES")
    exempt = {**rule,"expected_offscreen_frames":[2]}
    assert coverage_summary([row(1),row(2,0,coverage="offscreen")],exempt,[])["coverage_complete"]
    assert not coverage_summary([row(1),row(2)],exempt,[])["coverage_complete"]
    assert not coverage_summary([row(1),row(2,0,coverage="insufficient_samples")],exempt,[])["coverage_complete"]
    all_off = {**rule,"expected_offscreen_frames":[1,2]}
    assert coverage_summary([row(1,0,coverage="offscreen"),row(2,0,coverage="offscreen")],all_off,[])["status"] == "INCONCLUSIVE_NO_REQUIRED_SAMPLES"
    for rows in ([row(1),row(1)],[row(3)]):
        try:
            coverage_summary(rows,rule,[])
        except ValueError:
            pass
        else:
            raise AssertionError("invalid timeline accepted")
    # Integration: actual offscreen geometry cannot silently produce a clean run.
    cover.location.x = 1000
    target.location.x = 1000
    bpy.ops.object.camera_add(location=(0,0,8))
    scene.camera = bpy.context.object
    scene.camera.data.type = "ORTHO"
    scene.camera.data.ortho_scale = 5
    scene.render.resolution_x = scene.render.resolution_y = 32
    contract = {"start":1,"end":2,"visibility_rules":[{**rule,"object":target.name,"blockers":[cover.name]}]}
    result = run(scene,contract)
    assert not result["coverage_complete"]
    assert result["visibility"][0]["status"] == "PARTIAL_COVERAGE_INCONCLUSIVE"
    print("QA_INCREMENT22_FIXTURE_PASS", trials, "ray cases plus coverage and integration controls")

if __name__ == "__main__":
    main()
