"""FastAPI service exposing health check and RGB pixel CSV prediction."""

from typing import Any

from fastapi import FastAPI, File, Form, HTTPException, UploadFile

from practice1.practice1 import analyze_pixel_csv

app = FastAPI(title="Pixel Viewer API")


@app.get("/health")
def health() -> dict[str, str]:
    """Health check endpoint for Docker Compose."""
    return {"status": "ok"}


@app.post("/predict")
def predict(
    file: UploadFile = File(...),
    width: int = Form(...),
    height: int = Form(...),
) -> dict[str, Any]:
    """Validate uploaded RGB pixel CSV and return image data and stats."""
    try:
        return analyze_pixel_csv(file.file, width=width, height=height)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
