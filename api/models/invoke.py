from pydantic import BaseModel, Field


class InvokeRequest(BaseModel):
    code: str = Field(..., description="Python source code to execute inside the microVM")
    timeout_seconds: int = Field(5, ge=1, le=30, description="Maximum execution time")


class InvokeResponse(BaseModel):
    stdout: str
    stderr: str
    duration_ms: int
    vm_id: str | None = None
