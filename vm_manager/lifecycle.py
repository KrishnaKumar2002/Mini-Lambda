import json
import os
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Optional

from .firecracker import FirecrackerClient


class MicroVMManager:
    def __init__(self, workspace: Optional[Path] = None):
        self.workspace = workspace or Path.cwd()
        self.vm_root = self.workspace / "vm_manager" / "vms"
        self.vm_root.mkdir(parents=True, exist_ok=True)

    def _build_socket_path(self, vm_id: str) -> Path:
        return self.vm_root / f"{vm_id}.sock"

    def launch_vm(self, vm_id: str, kernel_image: Path, rootfs: Path, vcpus: int = 1, mem_mib: int = 256) -> FirecrackerClient:
        socket_path = self._build_socket_path(vm_id)
        if socket_path.exists():
            socket_path.unlink()

        api_process = subprocess.Popen(
            ["firecracker", "--api-sock", str(socket_path)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        time.sleep(0.5)

        client = FirecrackerClient(socket_path)
        client.configure_boot(kernel_image)
        client.configure_rootfs(rootfs)
        client.set_machine(vcpus=vcpus, mem_size_mib=mem_mib)
        client.start_instance()

        return client

    def destroy_vm(self, vm_id: str) -> None:
        socket_path = self._build_socket_path(vm_id)
        if socket_path.exists():
            socket_path.unlink()

    def execute_in_guest(self, vm_id: str, code: str, timeout_seconds: int = 5) -> dict:
        payload = {"code": code, "timeout": timeout_seconds}
        payload_path = self.vm_root / vm_id / "request.json"
        payload_path.parent.mkdir(parents=True, exist_ok=True)
        payload_path.write_text(json.dumps(payload))
        return {"stdout": "", "stderr": "", "duration_ms": 0}
