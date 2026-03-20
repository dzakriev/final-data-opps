import os
import time

from fastapi import FastAPI
from fastapi.responses import Response
from pydantic import BaseModel
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

from app.db import init_db, save_prediction
from app.logging_config import get_logger
from app.model import predict


app = FastAPI(title="ML Service", version="1.0.0")
logger = get_logger("ml-service")
model_version = os.getenv("MODEL_VERSION", "v1.0.0")

REQUEST_COUNT = Counter(
    "ml_service_requests_total",
    "Total prediction requests",
    ["endpoint"],
)
REQUEST_LATENCY = Histogram(
    "ml_service_request_latency_seconds",
    "Prediction request latency",
    ["endpoint"],
)


class PredictRequest(BaseModel):
    feature_1: float
    feature_2: float


class PredictResponse(BaseModel):
    prediction: float
    model_version: str
    latency_ms: float


@app.on_event("startup")
def on_startup() -> None:
    init_db()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/v1/predict", response_model=PredictResponse)
def run_prediction(payload: PredictRequest) -> PredictResponse:
    started = time.perf_counter()
    y_pred = predict(payload.feature_1, payload.feature_2)
    latency_ms = (time.perf_counter() - started) * 1000

    REQUEST_COUNT.labels(endpoint="/api/v1/predict").inc()
    REQUEST_LATENCY.labels(endpoint="/api/v1/predict").observe(latency_ms / 1000.0)

    logger.info(
        "prediction_requested",
        extra={
            "extra_data": {
                "endpoint": "/api/v1/predict",
                "feature_1": payload.feature_1,
                "feature_2": payload.feature_2,
                "prediction": y_pred,
                "latency_ms": latency_ms,
                "model_version": model_version,
            }
        },
    )

    save_prediction(
        feature_1=payload.feature_1,
        feature_2=payload.feature_2,
        prediction=y_pred,
        latency_ms=latency_ms,
        model_version=model_version,
    )

    return PredictResponse(
        prediction=y_pred,
        model_version=model_version,
        latency_ms=latency_ms,
    )


@app.get("/metrics")
def metrics() -> Response:
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
