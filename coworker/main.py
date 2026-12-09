"""Initial API skeleton. No agent execution or production readiness yet."""
from fastapi import FastAPI

app = FastAPI(title="CO-WORKER", version="0.1.0.dev0", docs_url=None, redoc_url=None, openapi_url=None)


@app.get("/health/live")
def liveness() -> dict[str, str]:
    return {"status": "alive"}


@app.get("/health/ready", status_code=503)
def readiness() -> dict[str, str]:
    # Fail closed until database, identity and runtime checks are implemented.
    return {"status": "not_ready"}
