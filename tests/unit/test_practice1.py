"""Minimal unit tests for pixel CSV analysis."""

import math
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from practice1.api import app
from practice1.practice1 import analyze_pixel_csv


def test_valid_heart_csv() -> None:
    """Check exact means derived from all 256 source pixels."""
    result = analyze_pixel_csv("data/heart_16x16.csv", width=16, height=16)
    expected_means = {"r": 239.4140625, "g": 154.8046875, "b": 168.1640625}
    assert len(result["pixels"]) == 256
    for channel, expected in expected_means.items():
        assert math.isclose(
            result["channel_means"][channel],
            expected,
            rel_tol=0.0,
            abs_tol=1e-9,
        )


def test_analysis_preserves_all_fields_and_unrounded_means(tmp_path: Path) -> None:
    csv_path = tmp_path / "pixels.csv"
    csv_path.write_text(
        "row,col,r,g,b,label\n"
        "0,0,0,10,20,first\n"
        "0,1,1,11,22,second\n"
        "0,2,0,11,21,third\n",
        encoding="utf-8",
    )

    result = analyze_pixel_csv(csv_path, width=3, height=1)

    assert result["pixels"] == [
        {"row": 0, "col": 0, "r": 0, "g": 10, "b": 20, "label": "first"},
        {"row": 0, "col": 1, "r": 1, "g": 11, "b": 22, "label": "second"},
        {"row": 0, "col": 2, "r": 0, "g": 11, "b": 21, "label": "third"},
    ]
    for channel, expected in {"r": 1 / 3, "g": 32 / 3, "b": 21.0}.items():
        assert math.isclose(
            result["channel_means"][channel],
            expected,
            rel_tol=0.0,
            abs_tol=1e-9,
        )


@pytest.mark.parametrize("empty_value", ["", "NaN"])
def test_missing_rgb_values_are_rejected(tmp_path: Path, empty_value: str) -> None:
    csv_path = tmp_path / "pixels.csv"
    csv_path.write_text(
        f"row,col,r,g,b\n0,0,{empty_value},10,20\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="missing or NaN"):
        analyze_pixel_csv(csv_path, width=1, height=1)


def test_bad_csv_raises_error() -> None:
    """測試缺少欄位的壞 CSV 是否會正確報錯。"""
    with pytest.raises(ValueError):
        analyze_pixel_csv("data/bad_pixels.csv", width=5, height=2)


def test_api_health_and_predict() -> None:
    """Verify /health and /predict endpoints return expected status codes."""
    client = TestClient(app)
    assert client.get("/health").status_code == 200

    with open("data/heart_16x16.csv", "rb") as csv_file:
        res = client.post(
            "/predict",
            files={"file": ("heart.csv", csv_file, "text/csv")},
            data={"width": 16, "height": 16},
        )
    assert res.status_code == 200
    assert res.json()["width"] == 16
