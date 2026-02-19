from fastapi import FastAPI, HTTPException
from sqlalchemy import text

from app.core.config import settings
from app.db.session import engine

app = FastAPI(title="wg-bms API", version="0.1.0")


@app.get("/health")
def health():
    # Liveness: the app process is running
    return {"status": "ok", "env": settings.app_env, "app": settings.app_name}


@app.get("/ready")
def ready():
    # Readiness: app can reach its critical dependencies (DB)
    # In production, we usually don't want this used as a public "DB test endpoint"
    # but it is very useful for platform readiness checks.
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"ready": True}
    except Exception:
        # Avoid leaking detailed DB errors to callers
        raise HTTPException(status_code=503, detail="Service not ready")
