from fastapi import APIRouter, HTTPException
from api.models.invoke import InvokeRequest, InvokeResponse
from vm_manager.scheduler import FunctionScheduler

router = APIRouter()

scheduler = FunctionScheduler()

@router.post("/invoke", response_model=InvokeResponse)
def invoke(request: InvokeRequest):
    try:
        result = scheduler.invoke(request.code, timeout_seconds=request.timeout_seconds)
        return result
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
