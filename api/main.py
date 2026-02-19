# This is the container entrypoint.
# In Azure Container Apps, the container will run this service the same way.

from fastapi import FastAPI
from sqlalchemy import text

from app.core.config import settings
from app.db.session import engine

app = FastAPI(title="wg-bms API", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok", "env": settings.app_env, "app": settings.app_name}


@app.get("/db-check")
def db_check():
    # I keep this endpoint temporarily during setup:
    # - confirms API can reach Postgres
    # We'll remove or protect it later in production.
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1")).scalar()
    return {"db": "ok", "result": result}
