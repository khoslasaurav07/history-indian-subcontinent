import argparse
import json
import sys
from pathlib import Path

import pygplates


DEFAULT_COASTLINES = Path(
    r"C:\Users\saura\Downloads\gplate_test\Muller_etal_2019_Global_Coastlines.gpmlz"
)
DEFAULT_ROTATIONS = Path(
    r"C:\Users\saura\Downloads\gplate_test\Muller_etal_2019_CombinedRotations.rot"
)
DEFAULT_OUTPUT_DIRECTORY = Path("production/generated/geology")
RECONSTRUCTION_TIMES = (100.00, 60.00)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate 100 Ma and 60 Ma Muller et al. 2019 coastline reconstructions."
    )
    parser.add_argument("--coastlines", type=Path, default=DEFAULT_COASTLINES)
    parser.add_argument("--rotations", type=Path, default=DEFAULT_ROTATIONS)
    parser.add_argument("--output-directory", type=Path, default=DEFAULT_OUTPUT_DIRECTORY)
    return parser.parse_args()


def coordinate_pairs(geometry: object):
    geometry_type = geometry.get("type")
    coordinates = geometry.get("coordinates")
    if geometry_type == "Point":
        yield coordinates
    elif geometry_type == "MultiPoint":
        yield from coordinates
    elif geometry_type in ("LineString", "Polygon"):
        for position in coordinates if geometry_type == "LineString" else coordinates[0]:
            yield position
    elif geometry_type == "MultiLineString":
        for line in coordinates:
            yield from line
    elif geometry_type == "MultiPolygon":
        for polygon in coordinates:
            for ring in polygon:
                yield from ring


def validate_geojson(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as source:
        data = json.load(source)

    features = data.get("features", [])
    coordinates = [
        position
        for feature in features
        if isinstance(feature.get("geometry"), dict)
        for position in coordinate_pairs(feature["geometry"])
    ]

    india_ids_and_names = {}
    for feature in features:
        properties = feature.get("properties", {})
        if not isinstance(properties, dict):
            continue
        plate_id = None
        feature_name = None
        for key, value in properties.items():
            normalized_key = str(key).upper()
            if normalized_key == "PLATEID1":
                plate_id = str(value)
            elif normalized_key in {"NAME", "Name"}:
                feature_name = str(value)

        if plate_id in {"501", "550", "7007", "7013"} or (
            feature_name and "INDIA" in feature_name.upper()
        ):
            india_ids_and_names[plate_id or "unknown"] = feature_name or plate_id

    if coordinates:
        longitudes = [position[0] for position in coordinates]
        latitudes = [position[1] for position in coordinates]
        longitude_range = (min(longitudes), max(longitudes))
        latitude_range = (min(latitudes), max(latitudes))
    else:
        longitude_range = (0.0, 0.0)
        latitude_range = (0.0, 0.0)

    return {
        "feature_count": len(features),
        "longitude_range": longitude_range,
        "latitude_range": latitude_range,
        "india_ids_and_names": india_ids_and_names,
    }


def main() -> int:
    args = parse_args()
    for required_path in (args.coastlines, args.rotations):
        if not required_path.is_file():
            print(f"ERROR: input file does not exist: {required_path}")
            return 1

    output_directory = args.output_directory
    output_directory.mkdir(parents=True, exist_ok=True)
    failures = []

    try:
        version = getattr(pygplates, "__version__", "unknown")
        print(f"pyGPlates version: {version}")

        for reconstruction_time in RECONSTRUCTION_TIMES:
            output_path = output_directory / (
                f"reconstructed_pygplates_{reconstruction_time:.2f}Ma.geojson"
            )
            print(f"Reconstruction time: {reconstruction_time:.2f} Ma")

            try:
                pygplates.reconstruct(
                    str(args.coastlines),
                    str(args.rotations),
                    str(output_path),
                    reconstruction_time,
                )
                if not output_path.is_file() or output_path.stat().st_size == 0:
                    raise RuntimeError("pyGPlates did not create a non-empty output file")

                validation = validate_geojson(output_path)
                if validation["feature_count"] == 0:
                    raise RuntimeError("GeoJSON contains no features")
                if validation["longitude_range"][0] < -180 or validation["longitude_range"][1] > 180:
                    raise RuntimeError(
                        f"longitude range is outside [-180, 180]: {validation['longitude_range']}"
                    )
                if validation["latitude_range"][0] < -90 or validation["latitude_range"][1] > 90:
                    raise RuntimeError(
                        f"latitude range is outside [-90, 90]: {validation['latitude_range']}"
                    )

                print(f"Output path: {output_path}")
                print(f"Export succeeded: yes ({output_path.stat().st_size} bytes)")
                print(f"Feature count: {validation['feature_count']}")
                print(f"Longitude range: {validation['longitude_range']}")
                print(f"Latitude range: {validation['latitude_range']}")
                print(
                    "India-related IDs/names: "
                    + json.dumps(validation["india_ids_and_names"], sort_keys=True)
                )
            except Exception as exc:
                failures.append((reconstruction_time, exc))
                print(f"Output path: {output_path}")
                print(f"Export succeeded: no")
                print(f"ERROR: {exc}", file=sys.stderr)
    except Exception as exc:
        print(f"ERROR: pyGPlates validation failed: {exc}", file=sys.stderr)
        return 1

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
