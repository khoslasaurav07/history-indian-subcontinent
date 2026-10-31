import argparse
import json
from pathlib import Path

import pygplates


DEFAULT_ROTATIONS = Path(
    r"C:\Users\saura\Downloads\gplate_test\Muller_etal_2019_CombinedRotations.rot"
)
DEFAULT_INPUT_GEOJSON = Path(
    "production/generated/geology/reconstructed_pygplates_100.00Ma.geojson"
)
DEFAULT_OUTPUT_JSON = Path(
    "production/generated/geology/plate501_100Ma_to_60Ma_rotation.json"
)
PLATE_ID = 501
FROM_TIME_MA = 100.0
TO_TIME_MA = 60.0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate the Plate 501 rigid motion from 100 Ma to 60 Ma."
    )
    parser.add_argument("--rotations", type=Path, default=DEFAULT_ROTATIONS)
    parser.add_argument("--input-geojson", type=Path, default=DEFAULT_INPUT_GEOJSON)
    parser.add_argument("--output-json", type=Path, default=DEFAULT_OUTPUT_JSON)
    return parser.parse_args()


def first_coordinate(coordinates: list) -> list:
    while isinstance(coordinates, list) and coordinates and isinstance(coordinates[0], list):
        coordinates = coordinates[0]
    return coordinates


def representative_plate_point(geojson_path: Path):
    with geojson_path.open("r", encoding="utf-8") as source:
        geojson = json.load(source)

    for feature in geojson.get("features", []):
        properties = feature.get("properties", {})
        if str(properties.get("PLATEID1")) != str(PLATE_ID):
            continue

        geometry = feature.get("geometry", {})
        coordinates = geometry.get("coordinates")
        if geometry.get("type") in {"Polygon", "MultiPolygon"} and coordinates:
            longitude, latitude = first_coordinate(coordinates)
            return pygplates.PointOnSphere(latitude, longitude), float(longitude), float(latitude)

    raise RuntimeError(f"No Polygon or MultiPolygon geometry found for Plate {PLATE_ID}")


def main() -> int:
    args = parse_args()
    if not args.rotations.is_file():
        print(f"ERROR: rotation file does not exist: {args.rotations}")
        return 1
    if not args.input_geojson.is_file():
        print(f"ERROR: input GeoJSON does not exist: {args.input_geojson}")
        return 1

    try:
        rotation_model = pygplates.RotationModel(str(args.rotations))
        finite_rotation = rotation_model.get_rotation(
            TO_TIME_MA,
            PLATE_ID,
            from_time=FROM_TIME_MA,
        )
        if finite_rotation is None:
            raise RuntimeError("RotationModel returned no rotation")

        latitude, longitude, angle_deg = (
            finite_rotation.get_lat_lon_euler_pole_and_angle_degrees()
        )
        _, angle_rad = finite_rotation.get_euler_pole_and_angle()
        pole, _ = finite_rotation.get_euler_pole_and_angle()
        axis_xyz = [float(value) for value in pole.to_xyz()]

        result = {
            "plate_id": PLATE_ID,
            "from_time_ma": FROM_TIME_MA,
            "to_time_ma": TO_TIME_MA,
            "euler_pole_latitude_deg": float(latitude),
            "euler_pole_longitude_deg": float(longitude),
            "angle_deg": float(angle_deg),
            "angle_rad": float(angle_rad),
            "axis_xyz": axis_xyz,
        }

        point, source_longitude, source_latitude = representative_plate_point(
            args.input_geojson
        )
        transformed_point = finite_rotation * point
        transformed_latitude, transformed_longitude = transformed_point.to_lat_lon()

        args.output_json.parent.mkdir(parents=True, exist_ok=True)
        with args.output_json.open("w", encoding="utf-8") as destination:
            json.dump(result, destination, indent=2)
            destination.write("\n")

        print(f"pyGPlates version: {getattr(pygplates, '__version__', 'unknown')}")
        print("RotationModel.get_rotation(): succeeded")
        print(
            "Call: rotation_model.get_rotation("
            f"{TO_TIME_MA}, {PLATE_ID}, from_time={FROM_TIME_MA})"
        )
        print(f"Plate ID: {PLATE_ID}")
        print(f"Euler pole latitude: {latitude:.12f} deg")
        print(f"Euler pole longitude: {longitude:.12f} deg")
        print(f"Rotation angle: {angle_deg:.12f} deg")
        print(f"Rotation angle: {angle_rad:.12f} rad")
        print(
            "Cartesian axis (x, y, z): "
            f"({axis_xyz[0]:.12f}, {axis_xyz[1]:.12f}, {axis_xyz[2]:.12f})"
        )
        print(f"Output JSON: {args.output_json}")
        print(
            "Representative Plate 501 point: "
            f"({source_longitude:.12f}, {source_latitude:.12f}) lon/lat"
        )
        print(
            "Transformed point: "
            f"({transformed_longitude:.12f}, {transformed_latitude:.12f}) lon/lat"
        )
        print(
            "Sanity check: pyGPlates finite rotation applied successfully "
            "(no exact 60 Ma vertex correspondence assumed)."
        )
        return 0
    except Exception as exc:
        print(f"ERROR: rigid Plate {PLATE_ID} motion validation failed: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
