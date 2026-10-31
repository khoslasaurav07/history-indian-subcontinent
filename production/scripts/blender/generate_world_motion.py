"""Precompute rigid motion for every plate represented in the 100 Ma GeoJSON."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import pygplates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--geojson', type=Path, required=True)
    parser.add_argument('--rotations', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.geojson.read_text(encoding='utf-8'))
    ids = sorted({int(f['properties']['PLATEID1']) for f in data['features']})
    model = pygplates.RotationModel(str(args.rotations))
    rotations = {str(plate): [] for plate in ids}
    for frame in range(1, 601):
        time_ma = 100 - 100 * (frame - 1) / 599
        for plate in ids:
            rotation = model.get_rotation(time_ma, plate, from_time=100,
                                          anchor_plate_id=0,
                                          use_identity_for_missing_plate_ids=False)
            if rotation is None:
                raise ValueError(f'No rotation for plate {plate}, frame {frame}, {time_ma} Ma')
            pole, angle = rotation.get_euler_pole_and_angle()
            axis = list(pole.to_xyz())
            if not all(math.isfinite(x) for x in [*axis, angle]):
                raise ValueError(f'Invalid rotation for plate {plate} at {time_ma}')
            if frame == 1:
                angle, axis = 0.0, [0.0, 0.0, 1.0]
            rotations[str(plate)].append([*axis, angle])
        if frame % 100 == 0:
            print(f'Computed frame {frame}/600 for {len(ids)} plates', flush=True)
    # Cross-check a rotated point against total rotations at all three review frames.
    for plate in ids:
        present = pygplates.PointOnSphere(12, 34)
        at100 = model.get_rotation(100, plate, use_identity_for_missing_plate_ids=False) * present
        for frame in (1, 300, 600):
            time_ma = 100 - 100 * (frame - 1) / 599
            stage = model.get_rotation(time_ma, plate, from_time=100,
                                       use_identity_for_missing_plate_ids=False)
            total = model.get_rotation(time_ma, plate, use_identity_for_missing_plate_ids=False)
            a, b = (stage * at100).to_xyz(), (total * present).to_xyz()
            if max(abs(x - y) for x, y in zip(a, b)) > 1e-9:
                raise ValueError(f'Stage/total rotation mismatch for {plate}, frame {frame}')
    result = dict(reference_time_ma=100, end_time_ma=0, fps=24, frames=600,
                  anchor_plate_id=0, pygplates_version=pygplates.__version__,
                  geometry_policy='Rigid transport of the existing 100 Ma coastline rings; no feature birth/death or deformation',
                  inputs={str(p): hashlib.sha256(p.read_bytes()).hexdigest()
                          for p in (args.geojson, args.rotations)},
                  plate_count=len(ids), rotations=rotations,
                  stage_total_point_check='PASS at frames 1, 300, 600 for every plate')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, separators=(',', ':'), allow_nan=False), encoding='utf-8')
    print(f'PASS: {len(ids)} plates, 600 frames, no missing rotations; {args.output}')


if __name__ == '__main__':
    main()
