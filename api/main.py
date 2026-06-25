from fastapi import FastAPI
from api.routes.invoke import router as invoke_router

app = FastAPI(
    title="mini-lambda-runtime",
    description="Minimal serverless runtime with Firecracker microVM isolation.",
    version="0.1.0",
)

app.include_router(invoke_router)

@app.get("/health")
def health():
    return {"status": "ok"}
