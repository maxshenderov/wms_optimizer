"""WMS Pallet Optimizer — точка входа FastAPI-приложения."""
import json
import logging
import os

import uvicorn
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from api.routes import router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)

app = FastAPI(
    title="WMS Pallet Optimizer",
    description="Python Optimization Engine для WMS — оптимальное размещение паллет (OR-Tools CP-SAT)",
    version="1.0.0",
)

# Подключение статических файлов (документация)
app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(router, prefix="/api", tags=["optimization"])


@app.get("/", include_in_schema=False)
async def root():
    """Главная страница — перенаправление на документацию."""
    return FileResponse("static/index.html")


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    config_path = os.path.join(os.path.dirname(__file__), "config", "settings.json")
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    api_cfg = cfg.get("api", {})
    uvicorn.run(
        "main:app",
        host=api_cfg.get("host", "0.0.0.0"),
        port=api_cfg.get("port", 8010),
        workers=api_cfg.get("workers", 1),
        reload=False,
    )
