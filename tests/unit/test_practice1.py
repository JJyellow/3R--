"""Minimal unit tests for pixel CSV analysis."""

import pytest

from practice1.practice1 import analyze_pixel_csv

from fastapi.testclient import TestClient

from practice1.api import app


def test_valid_heart_csv() -> None:
    """測試正常的 16x16 愛心 CSV 算出的 RGB 平均值是否正確。"""
    result = analyze_pixel_csv("data/heart_16x16.csv", width=16, height=16)
    assert result["channel_means"] == {"r": 239.41, "g": 154.8, "b": 168.16}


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