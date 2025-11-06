
from fastapi import FastAPI
from app.routers import draft, utils

app = FastAPI(title="growAI Jianying Assistant", version="0.1.0")

@app.get("/api/v1/health")
def health():
    return {"status": "ok", "version": "0.1.0"}

app.include_router(draft.router, prefix="/api/v1/draft", tags=["draft"])
app.include_router(utils.router, prefix="/api/v1/utils", tags=["utils"])
