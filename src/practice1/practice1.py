"""Core validation and RGB statistics logic for pixel CSV files."""

from pathlib import Path
from typing import IO, Any, Union

import pandas as pd

from .logger_config import logger

REQUIRED_COLUMNS = ["r", "g", "b"]


def analyze_pixel_csv(
    file_source: Union[str, Path, IO[bytes]],
    width: int,
    height: int,
) -> dict[str, Any]:
    """Validate an RGB pixel CSV against expected dimensions and compute stats."""
    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive integers.")

    try:
        df = pd.read_csv(file_source)
    except Exception as exc:
        raise ValueError(f"Failed to parse CSV file: {exc}") from exc

    if df.empty:
        raise ValueError("CSV file is empty.")

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required column(s): {', '.join(missing)}")

    expected_pixels = width * height
    if len(df) != expected_pixels:
        raise ValueError(
            f"Expected {expected_pixels} pixels for {width}x{height}, got {len(df)}."
        )

    if df.isna().any().any():
        raise ValueError("CSV values must not be missing or NaN.")

    sub = df.copy()
    for col in REQUIRED_COLUMNS:
        sub[col] = pd.to_numeric(sub[col], errors="coerce")
    if sub.isna().any().any():
        raise ValueError("All RGB values must be valid numbers without NaNs.")

    for channel in REQUIRED_COLUMNS:
        if (sub[channel] < 0).any() or (sub[channel] > 255).any():
            raise ValueError(f"Channel '{channel}' values must be between 0 and 255.")

    logger.info("Successfully validated %sx%s pixel CSV.", width, height)

    return {
        "width": width,
        "height": height,
        "channel_means": {
            "r": float(sub["r"].mean()),
            "g": float(sub["g"].mean()),
            "b": float(sub["b"].mean()),
        },
        "pixels": sub.to_dict(orient="records"),
    }


def hello_world(message):
    """Example function to say Hello world with a message"""
    logger.debug("This is DEBUG level log message")
    logger.info("This is INFO level log message")
    logger.warning("This is WARN level log message")
    logger.error("This is ERROR level log message")
    return f"Hello world!: {message}"


def repeat_three_times(value: str) -> str:
    """將輸入值去除前後空白後重複三次。"""
    if not value or not value.strip():
        raise ValueError("value cannot be empty")
    cleaned = value.strip()
    return "\n".join([cleaned] * 3)
