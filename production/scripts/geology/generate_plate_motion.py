import argparse
import json
import math
from pathlib import Path

import pygplates


DEFAULT_ROTATIONS = Path(
    r"C:\Users\saura\Downloads\gplate_test\Muller_etal_2019_CombinedRotations.rot"
)
DEFAULT_OUTPUT_JSON = Path(
    "production/generated/geology/plate501_motion_100Ma_to_60Ma.json"
)

PLATE_ID = 501
FPS = 24
DURATION_SECONDS = 25
TOTAL_FRAMES = 600
START_FRAME = 1
END_FRAME = 600
START_TIME_MA = 100.0
END_TIME_MA = 60.0
REFERENCE_TIME_MA = 100.0
IDENTITY_AXIS_XYZ = [0.0, 0.0, 1.0]
IDENTITY_ANGLE_THRESHOLD_RAD = 1e-12

EXPECTED_END_LATITUDE_DEG = 7.209258895986491
EXPECTED_END_LONGITUDE_DEG = -9.893266032475713
EXPECTED_END_ANGLE_RAD = 0.5853385763136766
ENDPOINT_TOLERANCE = 1e-9


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate the Plate 501 rigid-motion timeline for 100 Ma to 60 Ma."
    )
    parser.add_argument("--rotations", type=Path, default=DEFAULT_ROTATIONS)
    parser.add_argument("--output-json", type=Path, default=DEFAULT_OUTPUT_JSON)
    return parser.parse_args()


def geological_time(frame: int) -> float:
    progress = (frame - START_FRAME) / (END_FRAME - START_FRAME)
    return START_TIME_MA + progress * (END_TIME_MA - START_TIME_MA)


def finite_rotation_values(finite_rotation, frame: int):
    pole, angle_rad = finite_rotation.get_euler_pole_and_angle()
    if frame == START_FRAME or abs(angle_rad) <= IDENTITY_ANGLE_THRESHOLD_RAD:
        return angle_rad if frame != START_FRAME else 0.0, IDENTITY_AXIS_XYZ

    axis_xyz = [float(value) for value in pole.to_xyz()]
    norm = math.sqrt(sum(value * value for value in axis_xyz))
    if not math.isfinite(norm) or norm == 0.0:
        raise RuntimeError(f"Invalid Euler rotation axis at frame {frame}")
    return float(angle_rad), [value / norm for value in axis_xyz]


def validate_motion(motion: dict):
    frames = motion["frames"]
    if len(frames) != TOTAL_FRAMES:
        raise RuntimeError(f"Expected {TOTAL_FRAMES} frames, found {len(frames)}")

    frame_numbers = [record["frame"] for record in frames]
    if len(set(frame_numbers)) != len(frame_numbers):
        raise RuntimeError("Frame numbers are not unique")
    if frame_numbers != list(range(START_FRAME, END_FRAME + 1)):
        raise RuntimeError("Frame numbers are incomplete or out of sequence")

    for record in frames:
        angle = record["angle_rad"]
        if not math.isfinite(angle):
            raise RuntimeError(f"Non-finite angle at frame {record['frame']}")
        axis = record["axis_xyz"]
        if len(axis) != 3 or not all(math.isfinite(value) for value in axis):
            raise RuntimeError(f"Non-finite axis at frame {record['frame']}")

    if motion["frames"][0]["time_ma"] != START_TIME_MA:
        raise RuntimeError("Frame 1 geological time is not 100.0 Ma")
    if not math.isclose(motion["frames"][-1]["time_ma"], END_TIME_MA, abs_tol=1e-12):
        raise RuntimeError("Frame 600 geological time is not 60.0 Ma")

    endpoint = motion["frames"][-1]
    if not math.isclose(
        endpoint["angle_rad"], EXPECTED_END_ANGLE_RAD, abs_tol=ENDPOINT_TOLERANCE
    ):
        raise RuntimeError("Frame 600 rotation angle differs from the validated result")


def main() -> int:
    args = parse_args()
    if not args.rotations.is_file():
        print(f"ERROR: rotation file does not exist: {args.rotations}")
        return 1

    try:
        rotation_model = pygplates.RotationModel(str(args.rotations))
        frames = []

        for frame in range(START_FRAME, END_FRAME + 1):
            time_ma = geological_time(frame)
            finite_rotation = rotation_model.get_rotation(
                time_ma,
                PLATE_ID,
                from_time=REFERENCE_TIME_MA,
            )
            if finite_rotation is None:
                raise RuntimeError(f"No rotation returned at frame {frame}")

            angle_rad, axis_xyz = finite_rotation_values(finite_rotation, frame)
            frames.append(
                {
                    "frame": frame,
                    "time_ma": float(time_ma),
                    "angle_rad": float(angle_rad),
                    "axis_xyz": [float(value) for value in axis_xyz],
                }
            )

        motion = {
            "plate_id": PLATE_ID,
            "fps": FPS,
            "duration_seconds": DURATION_SECONDS,
            "start_frame": START_FRAME,
            "end_frame": END_FRAME,
            "start_time_ma": START_TIME_MA,
            "end_time_ma": END_TIME_MA,
            "reference_time_ma": REFERENCE_TIME_MA,
            "frames": frames,
        }
        validate_motion(motion)

        args.output_json.parent.mkdir(parents=True, exist_ok=True)
        with args.output_json.open("w", encoding="utf-8") as destination:
            json.dump(motion, destination, separators=(",", ":"), allow_nan=False)
            destination.write("\n")

        endpoint_latitude, endpoint_longitude, endpoint_angle_deg = (
            rotation_model.get_rotation(
                END_TIME_MA,
                PLATE_ID,
                from_time=REFERENCE_TIME_MA,
            ).get_lat_lon_euler_pole_and_angle_degrees()
        )
        if not math.isclose(
            endpoint_latitude, EXPECTED_END_LATITUDE_DEG, abs_tol=ENDPOINT_TOLERANCE
        ):
            raise RuntimeError("Frame 600 Euler pole latitude differs from the validated result")
        if not math.isclose(
            endpoint_longitude, EXPECTED_END_LONGITUDE_DEG, abs_tol=ENDPOINT_TOLERANCE
        ):
            raise RuntimeError("Frame 600 Euler pole longitude differs from the validated result")

        endpoint = frames[-1]
        print(f"pyGPlates version: {getattr(pygplates, '__version__', 'unknown')}")
        print(f"Frame records: {len(frames)}")
        print(f"Frame 1 time: {frames[0]['time_ma']:.12f} Ma")
        print(f"Frame 300 time: {frames[299]['time_ma']:.12f} Ma")
        print(f"Frame 600 time: {frames[-1]['time_ma']:.12f} Ma")
        print(
            "Frame 600 rotation axis: "
            f"{endpoint['axis_xyz'][0]:.12f}, "
            f"{endpoint['axis_xyz'][1]:.12f}, "
            f"{endpoint['axis_xyz'][2]:.12f}"
        )
        print(f"Frame 600 rotation angle: {endpoint['angle_rad']:.12f} rad")
        print(
            f"Frame 600 Euler pole: {endpoint_latitude:.12f}, "
            f"{endpoint_longitude:.12f} deg lat/lon"
        )
        print(f"Output JSON: {args.output_json}")
        print(f"Output file size: {args.output_json.stat().st_size} bytes")
        print("Validation: 600 unique finite frames; axes and angles are finite")
        return 0
    except Exception as exc:
        print(f"ERROR: Plate {PLATE_ID} motion generation failed: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
