import json
import math
from pathlib import Path

import bpy
from mathutils import Quaternion, Vector


GEOJSON_100MA_PATH = r"D:\history-indian-subcontinent\production\generated\geology\reconstructed_pygplates_100.00Ma.geojson"
GEOJSON_60MA_PATH = r"D:\history-indian-subcontinent\production\generated\geology\reconstructed_pygplates_60.00Ma.geojson"
MOTION_JSON_PATH = r"D:\history-indian-subcontinent\production\generated\geology\plate501_motion_100Ma_to_60Ma.json"

PLATE_ID = 501
EXCLUDE_HIGHLIGHTED_PLATE_FROM_WORLD = True
INDIA_RADIUS = 1.005
WORLD_RADIUS = 1.003
IMPORT_WORLD_60MA_DEBUG = False
CAMERA_FOLLOW_INDIA = False
CAMERA_FRAME = 300  # Used only when CAMERA_FOLLOW_INDIA is False.
CAMERA_FILL = 0.80  # Globe diameter as a fraction of the narrower image dimension.
SPHERE_SEGMENTS = 128
SPHERE_RINGS = 64

ROOT_COLLECTION_NAME = "PrototypeA"
GLOBE_COLLECTION_NAME = "GEO_Globe"
INDIA_COLLECTION_NAME = "GEO_India_501"
WORLD_COLLECTION_NAME = "GEO_World_100Ma"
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
    if collection is not None:
        remove_collection_contents(collection)


def get_or_create_material(name, color, roughness=0.6):
    material = bpy.data.materials.get(name)
    if material is not None:
        return material

    material = bpy.data.materials.new(name)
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
    world = get_or_create_material(
        "MAT_World_Context", (0.48, 0.58, 0.66, 1.0), roughness=0.65
    )
    reference = get_or_create_material(
        "MAT_Debug_Reference", (0.2, 0.9, 0.65, 0.55), roughness=0.5
    )
    return earth, graticule, world, india, reference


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


def world_polygon_rings(geometry):
    if geometry is None:
        return
    geometry_type = geometry.get("type")
    coordinates = geometry.get("coordinates")
    if geometry_type == "Polygon":
        polygons = [coordinates]
    elif geometry_type == "MultiPolygon":
        polygons = coordinates
    else:
        return

    for polygon in polygons:
        for ring in polygon:
            if len(ring) >= 3:
                yield ring


def import_world_context(collection, geojson_path, radius, material):
    geojson_file = Path(geojson_path)
    if not geojson_file.is_file():
        raise FileNotFoundError("GeoJSON does not exist: {}".format(geojson_file))

    with geojson_file.open("r", encoding="utf-8") as source:
        geojson = json.load(source)

    features = geojson.get("features", [])
    curve = bpy.data.curves.new(
        name="World_100Ma_ContextCurve", type="CURVE"
    )
    curve.dimensions = "3D"
    curve.resolution_u = 1
    curve.bevel_depth = 0.0018
    curve.bevel_resolution = 0

    ring_count = 0
    for feature in features:
        # Keep the source GeoJSON complete; omit only the separately animated plate.
        if (EXCLUDE_HIGHLIGHTED_PLATE_FROM_WORLD
                and str(feature.get("properties", {}).get("PLATEID1")) == str(PLATE_ID)):
            continue
        geometry = feature.get("geometry")
        for ring in world_polygon_rings(geometry):
            coordinates = ring_coordinates(ring, radius)
            if len(coordinates) < 3:
                continue
            spline = curve.splines.new("POLY")
            spline.points.add(len(coordinates) - 1)
            for point, coordinate in zip(spline.points, coordinates):
                point.co = (coordinate[0], coordinate[1], coordinate[2], 1.0)
            spline.use_cyclic_u = True
            ring_count += 1

    obj = bpy.data.objects.new("World_100Ma_Coastlines", curve)
    link_object(collection, obj)
    obj.data.materials.append(material)
    return obj, len(features), ring_count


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


def create_india_camera(prototype, root, india_objects, motion):
    """Own camera only: center the globe and face the highlighted plate.

    Parenting the camera to the existing rotation root follows the plate without
    adding handlers, changing geology, or creating another animation action.
    """
    scene = bpy.context.scene
    points = [Vector(p.co[:3]) for obj in india_objects
              for spline in obj.data.splines for p in spline.points]
    if not points or not 0 < CAMERA_FILL < 1:
        raise ValueError('Camera requires India geometry and 0 < CAMERA_FILL < 1')
    # Bounding-box center avoids overweighting densely sampled coastline sections.
    direction = Vector(tuple((min(p[i] for p in points) + max(p[i] for p in points)) / 2
                             for i in range(3))).normalized()
    if direction.length < 0.5:
        raise ValueError('Could not determine India-facing camera direction')
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.pixel_aspect_x = scene.render.pixel_aspect_y = 1
    collection = create_child_collection(prototype, 'CAM_PrototypeA')
    data = bpy.data.cameras.new('PrototypeA_IndiaCamera')
    camera = bpy.data.objects.new('PrototypeA_IndiaCamera', data)
    collection.objects.link(camera)
    data.type = 'PERSP'
    data.lens = 50
    data.sensor_width = 36
    data.sensor_fit = 'HORIZONTAL'
    data.shift_x = data.shift_y = 0
    data.clip_start, data.clip_end = 0.01, 100
    aspect = scene.render.resolution_x / scene.render.resolution_y
    half_fov = math.atan(min(0.36, 0.36 / aspect))
    radius = max(1.0, WORLD_RADIUS, INDIA_RADIUS) + 0.01
    distance = radius / math.sin(math.atan(math.tan(half_fov) * CAMERA_FILL))
    if CAMERA_FOLLOW_INDIA:
        camera.parent = root
    else:
        if not 1 <= CAMERA_FRAME <= 600:
            raise ValueError('CAMERA_FRAME must be 1..600')
        direction = quaternion_from_record(motion['frames'][CAMERA_FRAME - 1]) @ direction
    camera.location = direction * distance
    camera.rotation_mode = 'QUATERNION'
    camera.rotation_quaternion = (-direction).to_track_quat('-Z', 'Y')
    scene.camera = camera
    # Make the result visible immediately when run in Blender's Text Editor.
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                area.spaces.active.region_3d.view_perspective = 'CAMERA'
    return camera


def build_scene():
    motion = load_motion()
    validate_endpoints(motion["frames"])

    remove_owned_scene_data()
    earth_material, graticule_material, world_material, india_material, reference_material = (
        create_materials()
    )

    prototype = bpy.data.collections.new(ROOT_COLLECTION_NAME)
    bpy.context.scene.collection.children.link(prototype)
    globe = create_child_collection(prototype, GLOBE_COLLECTION_NAME)
    india = create_child_collection(prototype, INDIA_COLLECTION_NAME)
    world = create_child_collection(prototype, WORLD_COLLECTION_NAME)
    debug = create_child_collection(prototype, DEBUG_COLLECTION_NAME)

    earth = create_globe(globe, earth_material)

    graticule_objects = create_graticule(globe, graticule_material)
    graticule_collection = create_child_collection(globe, "Graticule")
    for obj in graticule_objects:
        globe.objects.unlink(obj)
        graticule_collection.objects.link(obj)

    world_object, feature_count, world_ring_count = import_world_context(
        world, GEOJSON_100MA_PATH, WORLD_RADIUS, world_material
    )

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

    world_60ma_objects = []
    if IMPORT_WORLD_60MA_DEBUG:
        world_60ma_objects = [
            import_world_context(
                debug,
                GEOJSON_60MA_PATH,
                WORLD_RADIUS,
                reference_material,
            )[0]
        ]

    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = 600
    scene.render.fps = 24
    scene.frame_set(1)
    create_india_camera(prototype, root, india_objects, motion)
    bpy.context.view_layer.update()

    print("Prototype A scene created successfully")
    print("Sphere: Earth, {} segments, {} rings".format(SPHERE_SEGMENTS, SPHERE_RINGS))
    print("Graticule objects: {}".format(len(graticule_objects)))
    print(
        "World 100 Ma features/rings: {}/{}".format(feature_count, world_ring_count)
    )
    print("World coastline objects: 1")
    print("100 Ma Plate 501 objects: {}".format(len(india_objects)))
    print("60 Ma debug reference objects: {}".format(len(reference_objects)))
    print("Frames keyed: {}".format(len(motion["frames"])))
    print("Frame range: 1-600, FPS: 24")


if __name__ == "__main__":
    build_scene()
