import json
import math
from pathlib import Path

import bpy
from mathutils import Quaternion, Vector


# Defaults follow the checkout, never a particular workstation drive.
DATA_DIR = Path(__file__).resolve().parents[2] / "generated" / "geology"
GEOJSON_100MA_PATH = DATA_DIR / "reconstructed_pygplates_100.00Ma.geojson"
GEOJSON_60MA_PATH = DATA_DIR / "reconstructed_pygplates_60.00Ma.geojson"
MOTION_JSON_PATH = DATA_DIR / "plate501_motion_100Ma_to_60Ma.json"
OWNER = "prototype_a_helpers_v1"
OWNER_KEY = "prototype_a_owner"

PLATE_ID = 501
INDIA_RADIUS = 1.005
SPHERE_SEGMENTS = 128
SPHERE_RINGS = 64

ROOT_COLLECTION_NAME = "PrototypeA"
GLOBE_COLLECTION_NAME = "GEO_Globe"
INDIA_COLLECTION_NAME = "GEO_India_501"
DEBUG_COLLECTION_NAME = "DEBUG_References"
ROOT_NAME = "India_501_AnimationRoot"
EARTH_NAME = "Earth"
REFERENCE_NAME = "India_60Ma_Reference"


def remove_collection_contents(collection):
    objects = set(collection.all_objects)
    collections = list(collection.children)

    for child in collections:
        objects.update(child.all_objects)

        def remove_child_recursive(current):
            grandchildren = list(current.children)
            for grandchild in grandchildren:
                remove_child_recursive(grandchild)
                if grandchild.name in bpy.data.collections:
                    bpy.data.collections.remove(grandchild)

        remove_child_recursive(child)
        if child.name in bpy.data.collections:
            bpy.data.collections.remove(child)

    for obj in objects:
        data = obj.data
        bpy.data.objects.remove(obj, do_unlink=True)
        if data is not None and getattr(data, "users", 1) == 0:
            bpy.data.batch_remove([data])

    bpy.data.collections.remove(collection)


def remove_owned_scene_data():
    collection = bpy.data.collections.get(ROOT_COLLECTION_NAME)
    if collection is None:
        return
    collections = [collection, *collection.children_recursive]
    # Refuse legacy/name collisions and user additions rather than guessing ownership.
    for item in [*collections, *collection.all_objects]:
        if item.get(OWNER_KEY) != OWNER:
            raise ValueError("Unowned data inside PrototypeA: " + item.name +
                             "; use a fresh file or move it out before rebuilding")
    if collection.name not in bpy.context.scene.collection.children:
        raise ValueError("PrototypeA belongs to another scene")
    if any(c.users != 1 for c in collections):
        raise ValueError("PrototypeA collections are linked elsewhere; rebuild refused")
    owned_objects = set(collection.all_objects)
    for obj in owned_objects:
        if any(c not in collections for c in obj.users_collection):
            raise ValueError("Generated object linked elsewhere: " + obj.name)
        if any(child not in owned_objects for child in obj.children):
            raise ValueError("Unowned child attached to: " + obj.name)
    actions = {o.animation_data.action for o in owned_objects
               if o.animation_data and o.animation_data.action}
    remove_collection_contents(collection)
    for action in actions:
        if action.users == 0:
            bpy.data.actions.remove(action)


def get_or_create_material(name, color, roughness=0.6):
    name = "PA_" + name
    material = bpy.data.materials.get(name)
    if material is not None:
        if material.get(OWNER_KEY) != OWNER:
            raise ValueError("Unowned material collision: " + name)
        return material

    material = bpy.data.materials.new(name)
    material[OWNER_KEY] = OWNER
    material.diffuse_color = color
    material.use_nodes = True
    principled = material.node_tree.nodes.get("Principled BSDF")
    principled.inputs["Base Color"].default_value = color
    principled.inputs["Roughness"].default_value = roughness
    return material


def create_child_collection(parent, name):
    collection = bpy.data.collections.new(name)
    parent.children.link(collection)
    return collection


def create_materials():
    earth = get_or_create_material(
        "MAT_Earth_Base", (0.035, 0.12, 0.23, 1.0), roughness=0.8
    )
    graticule = get_or_create_material(
        "MAT_Graticule", (0.65, 0.78, 0.88, 1.0), roughness=0.5
    )
    india = get_or_create_material(
        "MAT_India_Highlight", (1.0, 0.45, 0.08, 1.0), roughness=0.45
    )
    reference = get_or_create_material(
        "MAT_Debug_Reference", (0.2, 0.9, 0.65, 0.55), roughness=0.5
    )
    return earth, graticule, india, reference


def link_object(collection, obj):
    collection.objects.link(obj)


def create_globe(collection, earth_material):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=SPHERE_SEGMENTS,
        ring_count=SPHERE_RINGS,
        radius=1.0,
        location=(0.0, 0.0, 0.0),
    )
    earth = bpy.context.object
    earth.name = EARTH_NAME
    for polygon in earth.data.polygons:
        polygon.use_smooth = True
    earth.data.materials.append(earth_material)
    for user_collection in list(earth.users_collection):
        user_collection.objects.unlink(earth)
    collection.objects.link(earth)
    return earth


def geographic_xyz(longitude_deg, latitude_deg, radius):
    longitude = math.radians(longitude_deg)
    latitude = math.radians(latitude_deg)
    latitude_cosine = math.cos(latitude)
    return (
        radius * latitude_cosine * math.cos(longitude),
        radius * latitude_cosine * math.sin(longitude),
        radius * math.sin(latitude),
    )


def create_curve_object(collection, name, points, material, cyclic=False, bevel=0.0018):
    curve = bpy.data.curves.new(name=name + "Curve", type="CURVE")
    curve.dimensions = "3D"
    curve.resolution_u = 1
    curve.bevel_depth = bevel
    curve.bevel_resolution = 0
    curve.resolution_u = 1

    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, coordinates in zip(spline.points, points):
        point.co = (coordinates[0], coordinates[1], coordinates[2], 1.0)
    spline.use_cyclic_u = cyclic

    obj = bpy.data.objects.new(name, curve)
    link_object(collection, obj)
    if material is not None:
        obj.data.materials.append(material)
    return obj


def create_graticule(collection, material):
    radius = 1.004
    longitude_objects = []
    latitude_objects = []

    for longitude in range(-150, 180, 30):
        points = [
            geographic_xyz(longitude, latitude, radius)
            for latitude in range(-90, 91, 2)
        ]
        longitude_objects.append(
            create_curve_object(
                collection,
                "Graticule_Lon_{:+03d}".format(longitude),
                points,
                material,
            )
        )

    for latitude in range(-60, 61, 30):
        points = [
            geographic_xyz(longitude, latitude, radius)
            for longitude in range(0, 361, 3)
        ]
        latitude_objects.append(
            create_curve_object(
                collection,
                "Graticule_Lat_{:+03d}".format(latitude),
                points,
                material,
                cyclic=True,
            )
        )

    return longitude_objects + latitude_objects


def ring_coordinates(ring, radius):
    points = []
    previous = None
    for longitude, latitude in ring:
        coordinate = geographic_xyz(longitude, latitude, radius)
        if previous is None or coordinate != previous:
            points.append(coordinate)
            previous = coordinate
    return points


def plate_polygon_objects(collection, name_prefix, geometry, radius, material):
    geometry_type = geometry.get("type")
    coordinates = geometry.get("coordinates")
    objects = []

    polygons = coordinates if geometry_type == "MultiPolygon" else [coordinates]
    polygon_index = 0
    for polygon in polygons:
        for ring in polygon:
            points = ring_coordinates(ring, radius)
            if len(points) >= 3:
                object_name = "{}_{:03d}".format(name_prefix, polygon_index)
                objects.append(
                    create_curve_object(
                        collection,
                        object_name,
                        points,
                        material,
                        cyclic=True,
                        bevel=0.0022,
                    )
                )
                polygon_index += 1
    return objects


def load_plate_features(path, plate_id):
    geojson_path = Path(path)
    if not geojson_path.is_file():
        raise FileNotFoundError("GeoJSON does not exist: {}".format(geojson_path))

    with geojson_path.open("r", encoding="utf-8") as source:
        geojson = json.load(source)

    features = geojson.get("features", [])
    plate_features = []
    for feature in features:
        properties = feature.get("properties", {})
        if str(properties.get("PLATEID1")) == str(plate_id):
            plate_features.append(feature.get("geometry"))

    if not plate_features:
        raise ValueError(
            "No Plate {} features found in {}".format(plate_id, geojson_path)
        )
    return plate_features


def import_plate_collection(collection, geojson_path, name_prefix, radius, material):
    objects = []
    for feature_index, geometry in enumerate(
        load_plate_features(geojson_path, PLATE_ID)
    ):
        objects.extend(
            plate_polygon_objects(
                collection,
                "{}_Feature{:03d}".format(name_prefix, feature_index),
                geometry,
                radius,
                material,
            )
        )
    return objects


def load_motion():
    motion_path = Path(MOTION_JSON_PATH)
    if not motion_path.is_file():
        raise FileNotFoundError("Motion JSON does not exist: {}".format(motion_path))

    with motion_path.open("r", encoding="utf-8") as source:
        motion = json.load(source)

    if motion.get("plate_id") != PLATE_ID:
        raise ValueError("Motion JSON plate_id is not 501")
    if motion.get("reference_time_ma") != 100.0:
        raise ValueError("Motion JSON must reference 100 Ma")
    if motion.get("start_frame") != 1 or motion.get("end_frame") != 600:
        raise ValueError("Motion JSON frame range must be 1-600")

    frames = motion.get("frames")
    if not isinstance(frames, list) or len(frames) != 600:
        raise ValueError("Motion JSON must contain exactly 600 frames")

    for frame_number, record in enumerate(frames, start=1):
        if record.get("frame") != frame_number:
            raise ValueError("Motion JSON frames must be sequential from 1 through 600")
        axis = record.get("axis_xyz")
        angle = record.get("angle_rad")
        if not isinstance(axis, list) or len(axis) != 3:
            raise ValueError("Frame {} has invalid axis_xyz".format(frame_number))
        if not all(math.isfinite(float(value)) for value in axis):
            raise ValueError("Frame {} axis contains NaN or Infinity".format(frame_number))
        if angle is None or not math.isfinite(float(angle)):
            raise ValueError("Frame {} angle is invalid".format(frame_number))

    for record in frames:
        quaternion_from_record(record)  # Reject zero axes before touching the scene.
    if motion.get("fps") != 24:
        raise ValueError("Motion fps must be 24")
    return motion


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
        slot = getattr(root.animation_data, "action_slot", None)
        for layer in action.layers:
            for strip in layer.strips:
                channelbag = None
                if hasattr(strip, "channelbag"):
                    try:
                        channelbag = strip.channelbag(slot)
                    except (AttributeError, TypeError):
                        pass
                if channelbag is not None and hasattr(channelbag, "fcurves"):
                    fcurves.extend(channelbag.fcurves)

    for fcurve in fcurves:
        if fcurve.data_path == "rotation_quaternion":
            for keyframe in fcurve.keyframe_points:
                keyframe.interpolation = "LINEAR"


def quaternion_from_record(record):
    angle = float(record["angle_rad"])
    if abs(angle) < 1e-12:
        return Quaternion()
    axis = Vector(record["axis_xyz"])
    if axis.length == 0.0:
        raise ValueError("Frame {} has a zero-length axis".format(record["frame"]))
    return Quaternion(axis.normalized(), angle)


def animate_root(root, frames):
    previous = None
    root.rotation_mode = "QUATERNION"
    root.rotation_quaternion = Quaternion()

    for record in frames:
        quaternion = quaternion_from_record(record)
        if previous is not None and quaternion.dot(previous) < 0.0:
            quaternion = quaternion.negated()
        previous = quaternion
        root.rotation_quaternion = quaternion
        root.keyframe_insert(
            data_path="rotation_quaternion", frame=int(record["frame"])
        )

    set_linear_quaternion_fcurves(root)


def validate_endpoints(frames):
    expected_axis = Vector((0.9773415203963104, -0.17045503787733715, 0.1254935558969631))
    final_axis = Vector(frames[-1]["axis_xyz"]).normalized()
    if abs(float(frames[0]["angle_rad"])) > 1e-12:
        raise ValueError("Frame 1 is not identity")
    if final_axis.dot(expected_axis.normalized()) < 1.0 - 1e-9:
        raise ValueError("Frame 600 axis differs from the validated rotation")
    if abs(float(frames[-1]["angle_rad"]) - 0.5853385763136766) > 1e-9:
        raise ValueError("Frame 600 angle differs from the validated rotation")


def build_scene():
    motion = load_motion()
    validate_endpoints(motion["frames"])

    # Validate every selected polygon before any destructive rebuild.
    for path in (GEOJSON_100MA_PATH, GEOJSON_60MA_PATH):
        for geometry in load_plate_features(path, PLATE_ID):
            if not geometry or geometry.get("type") not in {"Polygon", "MultiPolygon"}:
                raise ValueError("Plate 501 requires Polygon/MultiPolygon geometry")
            polygons = (geometry["coordinates"] if geometry["type"] == "MultiPolygon"
                        else [geometry["coordinates"]])
            if not polygons:
                raise ValueError("Empty plate geometry")
            for polygon in polygons:
                if not polygon:
                    raise ValueError("Empty polygon")
                for ring in polygon:
                    for lon, lat in ring:
                        if not (math.isfinite(lon) and math.isfinite(lat)
                                and -180 <= lon <= 180 and -90 <= lat <= 90):
                            raise ValueError("Invalid longitude/latitude")
                    if len(ring_coordinates(ring, INDIA_RADIUS)) < 3:
                        raise ValueError("Degenerate polygon ring")
    remove_owned_scene_data()
    earth_material, graticule_material, india_material, reference_material = (
        create_materials()
    )

    prototype = bpy.data.collections.new(ROOT_COLLECTION_NAME)
    bpy.context.scene.collection.children.link(prototype)
    globe = create_child_collection(prototype, GLOBE_COLLECTION_NAME)
    india = create_child_collection(prototype, INDIA_COLLECTION_NAME)
    debug = create_child_collection(prototype, DEBUG_COLLECTION_NAME)

    earth = create_globe(globe, earth_material)

    graticule_objects = create_graticule(globe, graticule_material)
    graticule_collection = create_child_collection(globe, "Graticule")
    for obj in graticule_objects:
        globe.objects.unlink(obj)
        graticule_collection.objects.link(obj)

    india_objects = import_plate_collection(
        india, GEOJSON_100MA_PATH, "India_100Ma", INDIA_RADIUS, india_material
    )

    root = bpy.data.objects.new(ROOT_NAME, None)
    root.location = (0.0, 0.0, 0.0)
    root.scale = (1.0, 1.0, 1.0)
    india.objects.link(root)

    for obj in india_objects:
        world_matrix = obj.matrix_world.copy()
        obj.parent = root
        obj.matrix_world = world_matrix

    animate_root(root, motion["frames"])

    reference_objects = import_plate_collection(
        debug,
        GEOJSON_60MA_PATH,
        REFERENCE_NAME,
        INDIA_RADIUS,
        reference_material,
    )
    debug.hide_viewport = True
    debug.hide_render = True

    for item in [prototype, *prototype.children_recursive, *prototype.all_objects]:
        item[OWNER_KEY] = OWNER
    earth["prototype_a_role"] = "earth"
    root["prototype_a_role"] = "motion_root"
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = 600
    scene.render.fps = 24
    scene.render.fps_base = 1.0
    scene.frame_set(1)

    print("Prototype A scene created successfully")
    print("Sphere: Earth, {} segments, {} rings".format(SPHERE_SEGMENTS, SPHERE_RINGS))
    print("Graticule objects: {}".format(len(graticule_objects)))
    print("100 Ma Plate 501 objects: {}".format(len(india_objects)))
    print("60 Ma debug reference objects: {}".format(len(reference_objects)))
    print("Frames keyed: {}".format(len(motion["frames"])))
    print("Frame range: 1-600, FPS: 24")


if __name__ == "__main__":
    build_scene()
