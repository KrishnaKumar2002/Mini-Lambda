import time
import uuid
from dataclasses import dataclass
from pathlib import Path
from typing import Dict

from vm_manager.lifecycle import MicroVMManager


@dataclass
class InvocationResult:
    stdout: str
    stderr: str
    duration_ms: int
    vm_id: str


class FunctionScheduler:
    def __init__(self, workspace: Path = None):
        self.manager = MicroVMManager(workspace=workspace)
        self.vm_pool: Dict[str, str] = {}

    def _allocate_vm(self) -> str:
        vm_id = f"vm-{uuid.uuid4().hex[:8]}"
        self.vm_pool[vm_id] = "cold"
        return vm_id

    def invoke(self, code: str, timeout_seconds: int = 5) -> InvocationResult:
        vm_id = self._allocate_vm()
        return self._run_in_vm(vm_id, code, timeout_seconds)

    def _run_in_vm(self, vm_id: str, code: str, timeout_seconds: int) -> InvocationResult:
        kernel_path = Path("./rootfs/vmlinux")
        rootfs_path = Path("./rootfs/rootfs.ext4")
        start = time.perf_counter()
        self.manager.launch_vm(vm_id, kernel_path, rootfs_path)
        response = self.manager.execute_in_guest(vm_id, code, timeout_seconds=timeout_seconds)
        duration_ms = int((time.perf_counter() - start) * 1000)
        self.manager.destroy_vm(vm_id)
        return InvocationResult(stdout=response["stdout"], stderr=response["stderr"], duration_ms=duration_ms, vm_id=vm_id)
