"""Compare a manually selected crop in two retained conformance screenshots."""

import argparse
from collections import Counter
import json
import math
from pathlib import Path
from statistics import median

from conformance import read_ppm


def compare_rgb(reference: Path, candidate: Path, region: tuple[float, ...]) -> dict:
    if len(region) != 4 or not all(math.isfinite(value) for value in region):
        raise ValueError("region must contain four finite coordinates")
    left, top, right, bottom = region
    if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1):
        raise ValueError("region must be ordered and within [0, 1]")

    width, height, reference_pixels = read_ppm(reference)
    candidate_width, candidate_height, candidate_pixels = read_ppm(candidate)
    if (width, height) != (candidate_width, candidate_height):
        raise ValueError("frames must have the same pixel dimensions")

    # Include pixels whose centre is in the half-open crop.
    x0, x1 = (math.ceil(width * edge - 0.5) for edge in (left, right))
    y0, y1 = (math.ceil(height * edge - 0.5) for edge in (top, bottom))
    if x0 == x1 or y0 == y1:
        raise ValueError("region contains no pixel centres")
    expected_count = (x1 - x0) * (y1 - y0)

    def summarise(pixels: bytes) -> dict:
        crop = b"".join(
            pixels[(y * width + x0) * 3:(y * width + x1) * 3]
            for y in range(y0, y1)
        )
        colours = Counter(zip(crop[0::3], crop[1::3], crop[2::3]))
        dominant, count = colours.most_common(1)[0]
        return {
            "median_rgb": [median(crop[channel::3]) for channel in range(3)],
            "dominant_rgb": list(dominant),
            "dominant_fraction": count / expected_count,
        }

    baseline = summarise(reference_pixels)
    comparison = summarise(candidate_pixels)
    return {
        "frame_size": [width, height],
        "crop_pixels": [x0, y0, x1, y1],
        "pixel_count": expected_count,
        "reference": baseline,
        "candidate": comparison,
        "candidate_minus_reference": [
            end - start for start, end in zip(baseline["median_rgb"], comparison["median_rgb"])
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument(
        "--region", nargs=4, type=float, required=True,
        metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"),
        help="half-open crop in normalized frame coordinates",
    )
    args = parser.parse_args()
    try:
        result = compare_rgb(args.reference, args.candidate, tuple(args.region))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
