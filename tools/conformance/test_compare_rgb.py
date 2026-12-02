import pytest

from compare_rgb import compare_rgb


def write_ppm(path, width, height, pixels):
    path.write_bytes(f"P6\n{width} {height}\n255\n".encode() + b"".join(map(bytes, pixels)))
    return path


def test_compare_rgb_uses_only_requested_patch(tmp_path):
    baseline = write_ppm(tmp_path / "baseline.ppm", 2, 2, [(200, 210, 40)] + [(0, 0, 0)] * 3)
    candidate = write_ppm(tmp_path / "candidate.ppm", 2, 2, [(220, 230, 60)] + [(255, 255, 255)] * 3)
    result = compare_rgb(baseline, candidate, (0, 0, 0.5, 0.5))
    assert result["crop_pixels"] == [0, 0, 1, 1]
    assert result["pixel_count"] == 1
    assert result["reference"]["median_rgb"] == [200, 210, 40]
    assert result["candidate"]["dominant_fraction"] == 1
    assert result["candidate_minus_reference"] == [20, 20, 20]
    assert compare_rgb(baseline, baseline, (0, 0, 1, 1))["candidate_minus_reference"] == [0, 0, 0]


@pytest.mark.parametrize("region", [(0, 0, 0, 1), (0, 0, 1.1, 1), (0, 0, float("nan"), 1), (0, 0, 0.1, 0.1)])
def test_compare_rgb_rejects_invalid_or_empty_region(tmp_path, region):
    frame = write_ppm(tmp_path / "frame.ppm", 1, 1, [(255, 255, 255)])
    with pytest.raises(ValueError, match="region"):
        compare_rgb(frame, frame, region)


def test_compare_rgb_rejects_mismatched_dimensions(tmp_path):
    baseline = write_ppm(tmp_path / "baseline.ppm", 1, 1, [(255, 255, 255)])
    candidate = write_ppm(tmp_path / "candidate.ppm", 2, 1, [(255, 255, 255)] * 2)
    with pytest.raises(ValueError, match="same pixel dimensions"):
        compare_rgb(baseline, candidate, (0, 0, 1, 1))


@pytest.mark.parametrize("contents", [b"P6\n", b"P6\n0 1\n255\n"])
def test_compare_rgb_rejects_invalid_ppm(tmp_path, contents):
    frame = tmp_path / "frame.ppm"
    frame.write_bytes(contents)
    with pytest.raises(ValueError, match="PPM"):
        compare_rgb(frame, frame, (0, 0, 1, 1))
