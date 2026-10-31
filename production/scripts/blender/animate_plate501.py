import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Quaternion, Vector


MOTION_JSON_PATH = r"D:\history-indian-subcontinent\production\generated\geology\plate501_motion_100Ma_to_60Ma.json"

SOURCE_COLLECTION = "India_100Ma"
OUTPUT_COLLECTION = "India_501_Animated"
ROOT_NAME = "India_501_AnimationRoot"

EXPECTED_PLATE_ID = 501
EXPECTED_REFERENCE_TIME_MA = 100.0
EXPECTED_START_FRAME = 1
EXPECTED_END_FRAME = 600
EXPECTED_FRAME_COUNT = 600

EXPECTED_END_AXIS = Vector((0.9773415203963104, -0.17045503787733715, 0.1254935558969631))
EXPECTED_END_ANGLE_RAD = 0.5853385763136766


def require_finite(value, label):
    if isinstance(value, (list, tuple)):
        values = value
    else:
        values = [value]
    if not all(math.isfinite(float(item)) for item in values):
        raise ValueError(f"{label} contains NaN or Infinity")


def load_and_validate_motion():
    motion_path = Path(MOTION_JSON_PATH)
    if not motion_path.is_file():
        raise FileNotFoundError("Motion JSON does not exist: {}".format(motion_path))

    with motion_path.open("r", encoding="utf-8") as source:
        motion = json.load(source)

    required_metadata = (
        ("plate_id", EXPECTED_PLATE_ID),
        ("reference_time_ma", EXPECTED_REFERENCE_TIME_MA),
        ("start_frame", EXPECTED_START_FRAME),
        ("end_frame", EXPECTED_END_FRAME),
    )
    for key, expected in required_metadata:
        if motion.get(key) != expected:
            raise ValueError(
                "{} must be {}, found {}".format(key, expected, motion.get(key))
            )

    frames = motion.get("frames")
    if not isinstance(frames, list):
        raise ValueError("Motion JSON 'frames' must be a list")
    if len(frames) != EXPECTED_FRAME_COUNT:
        raise ValueError(
            "Expected {} frame records, found {}".format(EXPECTED_FRAME_COUNT, len(frames))
        )

    expected_numbers = list(range(EXPECTED_START_FRAME, EXPECTED_END_FRAME + 1))
    frame_numbers = [record.get("frame") for record in frames]
    if frame_numbers != expected_numbers:
        raise ValueError("Frame records must be sequential from 1 through 600")

    for record in frames:
        frame_number = record["frame"]
        if "axis_xyz" not in record or "angle_rad" not in record:
            raise ValueError(
                "Frame {} is missing axis_xyz or angle_rad".format(frame_number)
            )
        axis = record["axis_xyz"]
        angle = record["angle_rad"]
        if not isinstance(axis, list) or len(axis) != 3:
            raise ValueError("Frame {} axis_xyz must contain three values".format(frame_number))
        require_finite(axis, "Frame {} axis_xyz".format(frame_number))
        require_finite(angle, "Frame {} angle_rad".format(frame_number))

    return motion


def remove_generated_data():
    generated_objects = set()
    generated_data = set()
    for collection in (bpy.data.collections.get(OUTPUT_COLLECTION),):
        if collection is not None:
            for obj in list(collection.all_objects):
                generated_objects.add(obj)
                if obj.data is not None and hasattr(obj.data, "users"):
                    generated_data.add(obj.data)

    root = bpy.data.objects.get(ROOT_NAME)
    if root is not None:
        generated_objects.add(root)

    for obj in generated_objects:
        bpy.data.objects.remove(obj, do_unlink=True)

    source_data_ids = {
        obj.data.as_pointer()
        for obj in bpy.data.collections[SOURCE_COLLECTION].all_objects
        if obj.data is not None
    }
    for data in generated_data:
        if data.users == 0 and data.as_pointer() not in source_data_ids:
            bpy.data.batch_remove([data])

    generated_collection = bpy.data.collections.get(OUTPUT_COLLECTION)
    if generated_collection is not None:
        bpy.data.collections.remove(generated_collection)


def duplicate_data(source_data):
    if hasattr(source_data, "copy"):
        return source_data.copy()
    return None


def create_output_collection():
    collection = bpy.data.collections.get(OUTPUT_COLLECTION)
    if collection is not None:
        return collection
    collection = bpy.data.collections.new(OUTPUT_COLLECTION)
    bpy.context.scene.collection.children.link(collection)
    return collection


def duplicate_source_geometry(source_collection, output_collection, root):
    duplicated_objects = []

    for source_object in source_collection.objects:
        duplicate = source_object.copy()
        world_matrix = source_object.matrix_world.copy()

        if source_object.data is not None:
            duplicate.data = duplicate_data(source_object.data)

        bpy.context.scene.collection.objects.link(duplicate)
        duplicate.parent = root
        duplicate.matrix_world = world_matrix
        duplicate.matrix_parent_inverse = root.matrix_world.inverted()

        output_collection.objects.link(duplicate)
        duplicated_objects.append(duplicate)

    return duplicated_objects


def remove_duplicate_from_scene_collection(obj):
    scene_collection = bpy.context.scene.collection
    if obj.name in scene_collection.objects:
        scene_collection.objects.unlink(obj)


def quaternion_from_frame(record):
    angle_rad = float(record["angle_rad"])
    axis_values = [float(value) for value in record["axis_xyz"]]
    axis = Vector(axis_values)

    if abs(angle_rad) < 1e-12:
        return Quaternion()

    axis_length = axis.length
    if axis_length == 0.0:
        raise ValueError("Frame {} has a zero-length rotation axis".format(record["frame"]))
    axis.normalize()
    return Quaternion(axis, angle_rad)


def ensure_quaternion_continuity(quaternion, previous_quaternion):
    if previous_quaternion is not None and quaternion.dot(previous_quaternion) < 0.0:
        return quaternion.negated()
    return quaternion


def set_linear_quaternion_fcurves(root):
    if root.animation_data is None:
        return

    action = getattr(root.animation_data, "action", None)
    if action is None:
        return

    fcurves = []
    if hasattr(action, "fcurves"):
        fcurves.extend(action.fcurves)
    elif getattr(action, "is_action_layered", False):
        action_slot = getattr(root.animation_data, "action_slot", None)
        for layer in action.layers:
            for strip in layer.strips:
                channelbag = None
                if hasattr(strip, "channelbag"):
                    try:
                        channelbag = strip.channelbag(action_slot)
                    except (AttributeError, TypeError):
                        channelbag = getattr(strip, "channelbags", None)
                if channelbag is not None and hasattr(channelbag, "fcurves"):
                    fcurves.extend(channelbag.fcurves)

    for fcurve in fcurves:
        if fcurve.data_path != "rotation_quaternion":
            continue
        for keyframe in fcurve.keyframe_points:
            keyframe.interpolation = "LINEAR"


def validate_endpoints(frames):
    first = frames[0]
    if abs(float(first["angle_rad"])) > 1e-12:
        raise ValueError("Frame 1 is not effectively identity")

    final = frames[-1]
    final_axis = Vector(final["axis_xyz"])
    final_angle = float(final["angle_rad"])
    final_axis.normalize()
    expected_axis = EXPECTED_END_AXIS.normalized()

    if final_axis.dot(expected_axis) < 1.0 - 1e-9:
        raise ValueError("Frame 600 axis differs from the validated Plate 501 rotation")
    if abs(final_angle - EXPECTED_END_ANGLE_RAD) > 1e-9:
        raise ValueError("Frame 600 angle differs from the validated Plate 501 rotation")


def main():
    try:
        motion = load_and_validate_motion()
        validate_endpoints(motion["frames"])

        source_collection = bpy.data.collections.get(SOURCE_COLLECTION)
        if source_collection is None:
            raise ValueError(
                "Source collection '{}' does not exist".format(SOURCE_COLLECTION)
            )

        remove_generated_data()
        output_collection = create_output_collection()

        root = bpy.data.objects.new(ROOT_NAME, None)
        root.location = (0.0, 0.0, 0.0)
        root.scale = (1.0, 1.0, 1.0)
        root.rotation_mode = "QUATERNION"
        output_collection.objects.link(root)

        duplicated_objects = duplicate_source_geometry(
            source_collection, output_collection, root
        )
        for obj in duplicated_objects:
            remove_duplicate_from_scene_collection(obj)

        previous_quaternion = None
        for record in motion["frames"]:
            frame_number = int(record["frame"])
            quaternion = quaternion_from_frame(record)
            quaternion = ensure_quaternion_continuity(
                quaternion, previous_quaternion
            )
            previous_quaternion = quaternion

            root.rotation_quaternion = quaternion
            root.keyframe_insert(
                data_path="rotation_quaternion", frame=frame_number
            )

        set_linear_quaternion_fcurves(root)

        scene = bpy.context.scene
        scene.frame_start = EXPECTED_START_FRAME
        scene.frame_end = EXPECTED_END_FRAME
        scene.render.fps = 24
        scene.frame_set(EXPECTED_START_FRAME)
        output_collection.hide_viewport = False
        output_collection.hide_render = False

        print("Plate 501 animation created successfully")
        print("Objects duplicated: {}".format(len(duplicated_objects)))
        print("Frames keyed: {}".format(len(motion["frames"])))
        print("Frame range: {}-{}".format(EXPECTED_START_FRAME, EXPECTED_END_FRAME))
        print("FPS: {}".format(scene.render.fps))
        print("Geological time: 100 Ma -> 60 Ma")

    except Exception as exc:
        print("ERROR: {}".format(exc), file=sys.stderr)
        raise


if __name__ == "__main__":
    main()
