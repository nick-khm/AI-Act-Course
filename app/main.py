import os
import uuid
import time
import json
import hmac
import hashlib
from datetime import datetime, timezone

import joblib
import structlog
from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI(
    title="Iris Prediction API",
    version="1.0.0"
)

# Load model and metadata
model = joblib.load("model_artifacts/model.pkl")
metadata = joblib.load("model_artifacts/model_metadata.pkl")

# Audit configuration
LOG_FILE = "logs/audit.jsonl"
AUDIT_HMAC_KEY = os.environ["AUDIT_HMAC_KEY"]

os.makedirs("logs", exist_ok=True)

# Structured logging
structlog.configure(
    processors=[
        structlog.processors.add_log_level,
        structlog.processors.TimeStamper(fmt="iso", utc=True),
        structlog.processors.JSONRenderer(),
    ]
)

log = structlog.get_logger()


class IrisInput(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float
    user_id: str


def write_log(entry: dict):
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")


def pseudonymize_user_id(user_id: str) -> str:
    return hmac.new(
        AUDIT_HMAC_KEY.encode(),
        user_id.encode(),
        hashlib.sha256
    ).hexdigest()


@app.middleware("http")
async def audit_middleware(request: Request, call_next):
    request.state.request_id = str(uuid.uuid4())
    start = time.perf_counter()

    response = await call_next(request)

    latency_ms = int((time.perf_counter() - start) * 1000)

    log.info(
        "http_request",
        request_id=request.state.request_id,
        endpoint=request.url.path,
        status_code=response.status_code,
        latency_ms=latency_ms
    )

    response.headers["X-Request-ID"] = request.state.request_id

    return response


@app.get("/")
def root():
    return {"message": "Iris Prediction API is running"}


@app.post("/predict")
def predict(data: IrisInput, request: Request):
    start = time.perf_counter()

    features = [
        data.sepal_length,
        data.sepal_width,
        data.petal_length,
        data.petal_width
    ]

    prediction = int(model.predict([features])[0])
    confidence = float(model.predict_proba([features])[0].max())

    latency_ms = int((time.perf_counter() - start) * 1000)

    input_hash = hashlib.sha256(
        json.dumps(features).encode()
    ).hexdigest()

    entry = {
        "request_id": request.state.request_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        **metadata,
        "input_hash": input_hash,
        "prediction": prediction,
        "confidence": confidence,
        "latency_ms": latency_ms,
        "user_id_pseudo": pseudonymize_user_id(data.user_id)
    }

    write_log(entry)

    return {
        "request_id": request.state.request_id,
        "prediction": prediction,
        "confidence": confidence
    }
