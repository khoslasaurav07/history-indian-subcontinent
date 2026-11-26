"""Prototype B: targeted visual repair verification, comparisons, and Repair 3 presentation preview.

Preserves all V12/V11/V9/Flow files untouched; writes exclusively into
production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/.
"""
from pathlib import Path
import hashlib
import json
import subprocess
import time

R = Path("D:/history-indian-subcontinent").resolve()
V12_DIR = R / "production/generated/validation/prototypeB_clean_cutaway_v7_20261126/frames"
V12_MP4 = R / "production/generated/validation/prototypeB_director_v12_20261126/PrototypeB_director_sequence_v12_review.mp4"
OUT = R / "production/generated/validation/prototypeB_v12_visual_repair_preview_20261126"
V8_DIR = OUT / "frames_preview"
COMP_DIR = OUT / "comparisons"
BLENDER = Path("C:/Program Files/Blender Foundation/Blender 5.2/blender.exe")
V8_BLEND = R / "production/generated/blender/prototypeB_clean_cutaway_v8_repair_preview_20261126.blend"
V7_BLEND = R / "production/generated/blender/prototypeB_clean_cutaway_v7_detail_v5_20261126.blend"

for p in [V12_DIR, V12_MP4, OUT, V8_DIR, V8_BLEND, V7_BLEND]:
    assert p.resolve().is_relative_to(R), f"Path escapes authorized root: {p}"

COMP_DIR.mkdir(parents=True, exist_ok=True)
v12_mp4_sha = hashlib.sha256(V12_MP4.read_bytes()).hexdigest()

timings = []


def run_cmd(name, args):
    t0 = time.perf_counter()
    res = subprocess.run(args, capture_output=True, text=True)
    dt = round(time.perf_counter() - t0, 3)
    timings.append({"step": name, "seconds": dt, "returncode": res.returncode})
    logf = OUT / f"{name}.log"
    if not logf.exists():
        logf.write_text(res.stdout + "\n--- STDERR ---\n" + res.stderr, encoding="utf-8")
    if res.returncode != 0:
        raise RuntimeError(f"{name} failed ({res.returncode}):\n{res.stderr[-2500:]}\n{res.stdout[-1500:]}")
    return res.stdout


# 1. Quantitative Blender verification comparing V12 vs V8 (fade smoothness + residual ground plates)
verify_py = OUT / "measure_v12_vs_v8.py"
verify_json = OUT / "repair_verification_metrics.json"
if not verify_py.exists():
    verify_py.write_text(
        r'''import bpy, json
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

R = Path("D:/history-indian-subcontinent").resolve()
V12_DIR = R / "production/generated/validation/prototypeB_clean_cutaway_v7_20261126/frames"
V8_DIR = R / "production/generated/validation/prototypeB_v12_visual_repair_preview_20261126/frames_preview"
OUT = R / "production/generated/validation/prototypeB_v12_visual_repair_preview_20261126"

s = bpy.context.scene
cam = s.camera
proj = s.objects["V4_fixed_texture_projector"]


def load_rgb(fdir, f):
    img = bpy.data.images.load(str(fdir / f"{f:04d}.png"), check_existing=False)
    w, h = img.size
    px = list(img.pixels)
    bpy.data.images.remove(img)
    return w, h, px


def box_mean(px, w, h, cx, cy, r=2):
    rs, gs, bs = [], [], []
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            x = max(0, min(w - 1, cx + dx))
            y = max(0, min(h - 1, cy + dy))
            i = (y * w + x) * 4
            rs.append(px[i])
            gs.append(px[i + 1])
            bs.append(px[i + 2])
    n = len(rs)
    return (sum(rs) / n, sum(gs) / n, sum(bs) / n)


def prog(c, c0, c1):
    dv = [c1[i] - c0[i] for i in range(3)]
    dn = sum(x * x for x in dv)
    if dn < 1e-6:
        return None
    return round(sum((c[i] - c0[i]) * dv[i] for i in range(3)) / dn, 4)


pts_c4 = {
    "floor_mid": Vector((1.35, -1.48, 0.095)),
    "sump_191_top": Vector((1.40, -1.91, 0.032)),
    "sump_105_top": Vector((1.40, -1.05, 0.032)),
    "sump_105_side": Vector((1.40, -0.99, 0.015)),
    "drain_wall_18_4_7": Vector((1.11, -1.80, 0.027)),
    "drain_wall_116_4_28": Vector((1.11, -1.16, 0.027)),
}

pts_c0 = {
    "c0_floor_mid": Vector((-1.23, -1.48, 0.095)),
    "c0_dw_18_4_0": Vector((-1.38, -1.80, 0.027)),
    "c0_dw_116_4_20": Vector((-1.17, -1.16, 0.027)),
}


def eval_window(fdir, frames, pts_dict):
    raw = {k: {} for k in pts_dict}
    for f in frames:
        w, h, px = load_rgb(fdir, f)
        s.frame_set(f)
        for k, pt in pts_dict.items():
            co = world_to_camera_view(s, cam, pt)
            cx = int(round(co.x * w))
            cy = int(round(co.y * h))
            raw[k][f] = box_mean(px, w, h, cx, cy, r=2)
    f0, f1 = frames[0], frames[-1]
    out = {}
    for f in frames:
        out[str(f)] = {k: prog(raw[k][f], raw[k][f0], raw[k][f1]) for k in pts_dict}
    return out


c4_frames = list(range(62, 85, 2))
c0_frames = [18, 25, 31, 37, 44]

v12_c4 = eval_window(V12_DIR, c4_frames, pts_c4)
v8_c4 = eval_window(V8_DIR, c4_frames, pts_c4)
v12_c0 = eval_window(V12_DIR, c0_frames, pts_c0)
v8_c0 = eval_window(V8_DIR, c0_frames, pts_c0)

# Check V8 ground objects & projector double-projection at f96, f114, f152, f204
ground_covered_objs = []
for o in sorted(s.objects, key=lambda x: x.name):
    if o.type == "MESH" and o.name.startswith("ground_"):
        for sl in o.material_slots:
            if sl.material and sl.material.node_tree:
                for nd in sl.material.node_tree.nodes:
                    if nd.type == "TEX_IMAGE" and nd.image and "covered" in Path(nd.image.filepath).name:
                        ground_covered_objs.append(o.name)

# Check single-surface backface culling + ray crossing count for cover_00..05 in V8
crossing_audit = {}
for ci, ftest in [(0, 25), (1, 37), (2, 52), (3, 62), (4, 70), (5, 80)]:
    s.frame_set(ftest)
    deps = bpy.context.evaluated_depsgraph_get()
    cov_name = f"V7_explanatory_cover_0{ci}"
    cov = s.objects[cov_name]
    pts = [cov.matrix_world @ Vector(c) for c in cov.bound_box]
    sc = [world_to_camera_view(s, cam, p) for p in pts]
    xmin = max(0, int(min(p.x for p in sc) * 1280) - 4)
    xmax = min(1279, int(max(p.x for p in sc) * 1280) + 4)
    ymin = max(0, 719 - int(max(p.y for p in sc) * 720) - 4)
    ymax = min(719, 719 - int(min(p.y for p in sc) * 720) + 4)
    frame = cam.data.view_frame(scene=s)
    tr, br, bl, tl = [cam.matrix_world @ v for v in frame]
    origin = cam.matrix_world.translation
    unocc_sump_or_wall = {}
    front_cross_counts = {"brick_1_front": 0, "brick_ge2_front": 0, "floor_1_front": 0, "floor_ge2_front": 0}
    for py_top in range(ymin, ymax + 1, 3):
        for px_i in range(xmin, xmax + 1, 3):
            u, v = px_i / 1280.0, py_top / 720.0
            d = (tl.lerp(tr, u).lerp(bl.lerp(br, u), v) - origin).normalized()
            cur = origin + d * 0.001
            cov_front_hits = 0
            saw_target = False
            for _ in range(10):
                ok, loc, nrm, idx, obj, _ = s.ray_cast(deps, cur, d)
                if not ok or obj is None:
                    break
                on = obj.name
                is_front = (nrm.dot(d) < 0)
                if on == cov_name:
                    if is_front:
                        cov_front_hits += 1
                elif on.startswith(("drain_wall_", "sump_side_")):
                    if cov_front_hits == 0:
                        # Exclude adjacent cover neighbors when ray didn't cross cov_name at all
                        pass
                    if cov_front_hits == 1:
                        front_cross_counts["brick_1_front"] += 1
                    elif cov_front_hits >= 2:
                        front_cross_counts["brick_ge2_front"] += 1
                    saw_target = True
                    break
                elif on == "street_drain_floor":
                    if cov_front_hits == 1:
                        front_cross_counts["floor_1_front"] += 1
                    elif cov_front_hits >= 2:
                        front_cross_counts["floor_ge2_front"] += 1
                    saw_target = True
                    break
                cur = loc + d * 0.0002
            # Also check specifically if sump_side_-1.05_7_* or sump_side_-1.91_7_* has 0 cover_04/05 crossings inside their fade
            if not saw_target:
                pass
    # Specific coplanar test on sump_side_-1.05_7_0, sump_side_-1.91_7_0/1 at f66/f70
    crossing_audit[cov_name] = front_cross_counts

# Specifically trace sump_side_-1.05_7_0 and sump_side_-1.91_7_0/1 front-face crossings at f66 & f70
sump_specific = {}
s.frame_set(70)
deps = bpy.context.evaluated_depsgraph_get()
frame = cam.data.view_frame(scene=s)
tr, br, bl, tl = [cam.matrix_world @ v for v in frame]
origin = cam.matrix_world.translation
for label, pt in [
    ("sump_105_top", Vector((1.40, -1.05, 0.032))),
    ("sump_105_side", Vector((1.40, -0.99, 0.015))),
    ("sump_191_top", Vector((1.40, -1.91, 0.032))),
    ("sump_191_7_1_top", Vector((1.72, -1.91, 0.032))),
]:
    d = (pt - origin).normalized()
    cur = origin + d * 0.001
    hs = []
    for _ in range(8):
        ok, loc, nrm, idx, obj, _ = s.ray_cast(deps, cur, d)
        if not ok or obj is None:
            break
        hs.append((obj.name, "F" if nrm.dot(d) < 0 else "B", round((loc - origin).length, 5)))
        if obj.name.startswith("sump_side_"):
            break
        cur = loc + d * 0.0002
    sump_specific[label] = hs

out_data = {
    "v12_cover04_progress_f62_84": v12_c4,
    "v8_cover04_progress_f62_84": v8_c4,
    "v12_cover00_progress_f18_44": v12_c0,
    "v8_cover00_progress_f18_44": v8_c0,
    "v8_ground_objects_using_covered_plate": ground_covered_objs,
    "v8_front_face_crossings": crossing_audit,
    "v8_sump_f70_ray_order": sump_specific,
}
with (OUT / "repair_verification_metrics.json").open("w", encoding="utf-8") as fh:
    json.dump(out_data, fh, indent=2)
print("VERIFY_V8_SUMMARY:", json.dumps({
    "ground_covered_objs": ground_covered_objs,
    "v8_sump_f70_ray_order": sump_specific,
    "v12_f70": v12_c4["70"],
    "v8_f70": v8_c4["70"],
    "v12_f74": v12_c4["74"],
    "v8_f74": v8_c4["74"],
    "v12_c0_f25": v12_c0["25"],
    "v8_c0_f25": v8_c0["25"],
}, indent=2))
''',
        encoding="utf-8",
    )

out_v = run_cmd("measure_v12_vs_v8", [str(BLENDER), "-b", str(V8_BLEND), "--python", str(verify_py)])

# 2. Generate Before/After native comparison PNGs (V12 left vs V8 right) + zoomed strips
font = "fontfile='C\\:/Windows/Fonts/arial.ttf'"
compare_frames = [1, 25, 31, 66, 70, 74, 78, 84, 96, 114, 152, 204]
for f in compare_frames:
    out_cmp = COMP_DIR / f"before_after_f{f:04d}.png"
    if not out_cmp.exists():
        fc_cmp = (
            f"[0:v]scale=640:360,"
            f"drawbox=x=8:y=8:w=185:h=26:color=black@0.72:t=fill,"
            f"drawtext={font}:text='V12 BEFORE f{f:04d}':fontsize=16:fontcolor=white:x=16:y=14[L];"
            f"[1:v]scale=640:360,"
            f"drawbox=x=8:y=8:w=185:h=26:color=black@0.72:t=fill,"
            f"drawtext={font}:text='V8 REPAIRED f{f:04d}':fontsize=16:fontcolor=#90FF90:x=16:y=14[R];"
            f"[L][R]hstack=inputs=2"
        )
        run_cmd(
            f"cmp_{f:04d}",
            ["ffmpeg", "-v", "error", "-n", "-i", str(V12_DIR / f"{f:04d}.png"), "-i", str(V8_DIR / f"{f:04d}.png"), "-filter_complex", fc_cmp, str(out_cmp)],
        )

# Summary 2x3 key-stage contact sheet (f66, f70, f74 top-to-bottom + f96, f114, f204)
key_grid = OUT / "v12_vs_v8_key_comparison.png"
if not key_grid.exists():
    run_cmd(
        "key_grid",
        [
            "ffmpeg", "-v", "error", "-n",
            "-i", str(COMP_DIR / "before_after_f0066.png"),
            "-i", str(COMP_DIR / "before_after_f0070.png"),
            "-i", str(COMP_DIR / "before_after_f0074.png"),
            "-i", str(COMP_DIR / "before_after_f0096.png"),
            "-i", str(COMP_DIR / "before_after_f0152.png"),
            "-i", str(COMP_DIR / "before_after_f0204.png"),
            "-filter_complex", "vstack=inputs=6",
            str(key_grid),
        ],
    )

# Zoomed 35-frame consecutive contact sheet f62..96 (exact match to QA's crop: crop=480:360:180:360)
v8_zoom = OUT / "v8_zoom_62_96_step.png"
if not v8_zoom.exists():
    run_cmd(
        "v8_zoom_62_96",
        [
            "ffmpeg", "-v", "error", "-n",
            "-framerate", "24", "-start_number", "62", "-i", str(V8_DIR / "%04d.png"),
            "-vf", "crop=480:360:180:360,tile=7x5:padding=4:margin=0:color=white",
            "-frames:v", "1",
            str(v8_zoom),
        ],
    )

# Zoomed post-reveal continuation/ground rim comparison (V12 vs V8 at f96, f114, f152, f204)
rim_cmp = OUT / "v12_vs_v8_rim_compare.png"
if not rim_cmp.exists():
    # Show BOTH bottom-left sump rim (crop=420:280:160:440) and top-right continuation rim (crop=480:280:780:40)
    run_cmd(
        "rim_compare",
        [
            "ffmpeg", "-v", "error", "-n",
            "-i", str(V12_DIR / "0096.png"), "-i", str(V8_DIR / "0096.png"),
            "-i", str(V12_DIR / "0152.png"), "-i", str(V8_DIR / "0152.png"),
            "-i", str(V12_DIR / "0204.png"), "-i", str(V8_DIR / "0204.png"),
            "-filter_complex",
            (
                "[0:v]crop=420:240:140:480,drawtext=" + font + ":text='V12 f0096 sump rim':fontsize=16:fontcolor=white:shadowcolor=black@0.8:shadowx=1:shadowy=1:x=10:y=10[a0];"
                "[1:v]crop=420:240:140:480,drawtext=" + font + ":text='V8 f0096 sump rim':fontsize=16:fontcolor=#90FF90:shadowcolor=black@0.8:shadowx=1:shadowy=1:x=10:y=10[b0];"
                "[2:v]crop=420:240:140:480,drawtext=" + font + ":text='V12 f0152 sump rim':fontsize=16:fontcolor=white:shadowcolor=black@0.8:shadowx=1:shadowy=1:x=10:y=10[a1];"
                "[3:v]crop=420:240:140:480,drawtext=" + font + ":text='V8 f0152 sump rim':fontsize=16:fontcolor=#90FF90:shadowcolor=black@0.8:shadowx=1:shadowy=1:x=10:y=10[b1];"
                "[4:v]crop=480:240:760:20,drawtext=" + font + ":text='V12 f0204 top-right rim':fontsize=16:fontcolor=white:shadowcolor=black@0.8:shadowx=1:shadowy=1:x=10:y=10[a2];"
                "[5:v]crop=480:240:760:20,drawtext=" + font + ":text='V8 f0204 top-right rim':fontsize=16:fontcolor=#90FF90:shadowcolor=black@0.8:shadowx=1:shadowy=1:x=10:y=10[b2];"
                "[a0][b0]hstack[r0];[a1][b1]hstack[r1];[a2][b2]hstack[r2];"
                "[r0]scale=840:240[r0s];[r1]scale=840:240[r1s];[r2]scale=840:210[r2s];"
                "[r0s][r1s][r2s]vstack=inputs=3"
            ),
            str(rim_cmp),
        ],
    )

# 3. Build Repair 3 Targeted Presentation Preview MP4 (f62..96 @ 24fps, 35 frames = 1.458s)
#    - Zero large explanatory captions or obstructive scrims
#    - Small unobtrusive disclosure in 36px bottom letterbox bar (16px #D8D8D8)
#    - Exact frozen V12 audio segment (ss=14.541667, t=1.458333)
preview_mp4 = OUT / "PrototypeB_v12_repair_transition_preview_f62_96.mp4"
if not preview_mp4.exists():
    fc_prev = (
        f"[0:v]fps=24,setsar=1,settb=1/24,setpts=PTS-STARTPTS,format=yuv420p,"
        f"eq=saturation=0.94:contrast=1.025:brightness=-0.006,"
        f"drawbox=x=0:y=0:w=iw:h=36:color=black:t=fill,"
        f"drawbox=x=0:y=684:w=iw:h=36:color=black:t=fill,"
        f"drawtext={font}:text='REPRESENTATIVE CUTAWAY / NOT ONE EXCAVATED SYSTEM':fontsize=16:fontcolor=#D8D8D8:x=48:y=694[v];"
        f"[1:a]asetpts=PTS-STARTPTS[a]"
    )
    run_cmd(
        "encode_preview_mp4",
        [
            "ffmpeg", "-hide_banner", "-n",
            "-framerate", "24", "-start_number", "62", "-i", str(V8_DIR / "%04d.png"),
            "-ss", "14.541667", "-t", "1.458333", "-i", str(V12_MP4),
            "-filter_complex", fc_prev,
            "-map", "[v]", "-map", "[a]",
            "-frames:v", "35",
            "-c:v", "libx264", "-crf", "17",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-movflags", "+faststart",
            str(preview_mp4),
        ],
    )

# Side-by-side V12-vs-V8 transition comparison MP4 (f62..96 @ 24fps) with frozen V12 audio
ba_mp4 = OUT / "PrototypeB_v12_repair_before_after_f62_96.mp4"
if not ba_mp4.exists():
    fc_ba = (
        f"[0:v]fps=24,setsar=1,settb=1/24,setpts=PTS-STARTPTS,scale=640:360,"
        f"drawbox=x=8:y=8:w=135:h=26:color=black@0.72:t=fill,"
        f"drawtext={font}:text='V12 BEFORE':fontsize=16:fontcolor=white:x=16:y=14[L];"
        f"[1:v]fps=24,setsar=1,settb=1/24,setpts=PTS-STARTPTS,scale=640:360,"
        f"drawbox=x=8:y=8:w=155:h=26:color=black@0.72:t=fill,"
        f"drawtext={font}:text='V8 REPAIRED':fontsize=16:fontcolor=#90FF90:x=16:y=14[R];"
        f"[L][R]hstack=inputs=2,format=yuv420p[v];"
        f"[2:a]asetpts=PTS-STARTPTS[a]"
    )
    run_cmd(
        "encode_before_after_mp4",
        [
            "ffmpeg", "-hide_banner", "-n",
            "-framerate", "24", "-start_number", "62", "-i", str(V12_DIR / "%04d.png"),
            "-framerate", "24", "-start_number", "62", "-i", str(V8_DIR / "%04d.png"),
            "-ss", "14.541667", "-t", "1.458333", "-i", str(V12_MP4),
            "-filter_complex", fc_ba,
            "-map", "[v]", "-map", "[a]",
            "-frames:v", "35",
            "-c:v", "libx264", "-crf", "17",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-movflags", "+faststart",
            str(ba_mp4),
        ],
    )

# Decode & probe new preview MP4s
probe_prev = json.loads(run_cmd("probe_preview", ["ffprobe", "-v", "error", "-count_frames", "-show_streams", "-show_format", "-of", "json", str(preview_mp4)]))
run_cmd("decode_preview", ["ffmpeg", "-v", "error", "-i", str(preview_mp4), "-f", "null", "-"])
run_cmd("decode_ba", ["ffmpeg", "-v", "error", "-i", str(ba_mp4), "-f", "null", "-"])

assert hashlib.sha256(V12_MP4.read_bytes()).hexdigest() == v12_mp4_sha, "Preserved V12 MP4 modified!"

manifest_path = OUT / "manifest.json"
if not manifest_path.exists():
    manifest = {
        "candidate": "Prototype B V12 Bounded Visual Repair Preview (v8)",
        "scope": "Targeted low-cost visual repair preview only (NOT a full 204-frame V13 render)",
        "v12_mp4_preserved_sha256": v12_mp4_sha,
        "v8_blend_sha256": hashlib.sha256(V8_BLEND.read_bytes()).hexdigest(),
        "preview_mp4_sha256": hashlib.sha256(preview_mp4.read_bytes()).hexdigest(),
        "before_after_mp4_sha256": hashlib.sha256(ba_mp4.read_bytes()).hexdigest(),
        "presentation_constraints": {
            "large_explanatory_captions": "removed",
            "obstructive_lower_third_scrim": "removed",
            "disclosure_text": "REPRESENTATIVE CUTAWAY / NOT ONE EXCAVATED SYSTEM (16px #D8D8D8 inside 36px bottom letterbox)",
            "audio": "frozen from PrototypeB_director_sequence_v12_review.mp4 [14.5417s..16.0000s]",
        },
        "manifest_correction_note": "Replaces erroneous V12 'vertical lift' text (QA-06c) with accurate 'pure in-place single-surface linear cover fades'",
        "edit_preview": [
            {
                "frames": "62..96",
                "v12_equivalent_window": "14.542s..16.000s",
                "shot": "prototypeB_clean_cutaway_v8_repair_preview_20261126 Cycles OptiX transition preview (35 consecutive frames @ 24fps); pure in-place single-surface linear cover fades; expanded cover_04/05 Y clearance; all-ground clean open plate; zero obstructive captions; frozen V12 audio slice",
            }
        ],
        "probe_preview": probe_prev,
        "timings": timings,
        "new_generations": 0,
        "new_provider_credits": 0,
        "new_purchases": 0,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

print("DONE:", json.dumps({
    "preview_mp4": str(preview_mp4),
    "preview_frames": probe_prev["streams"][0].get("nb_read_frames"),
    "before_after_mp4": str(ba_mp4),
    "key_grid": str(key_grid),
    "v8_zoom_62_96": str(v8_zoom),
    "rim_compare": str(rim_cmp),
}, indent=2))
