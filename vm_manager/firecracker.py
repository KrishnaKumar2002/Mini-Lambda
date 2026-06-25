import http.client
import json
import socket
from pathlib import Path
from typing import Any


class UnixDomainHTTPConnection(http.client.HTTPConnection):
    def __init__(self, path: Path):
        super().__init__("localhost")
        self.unix_path = path

    def connect(self) -> None:
        self.sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.sock.connect(self.unix_path)


class FirecrackerClient:
    def __init__(self, socket_path: Path):
        self.socket_path = socket_path

    def _request(self, method: str, path: str, body: Any = None) -> dict:
        connection = UnixDomainHTTPConnection(self.socket_path)
        headers = {"Content-Type": "application/json"}
        payload = json.dumps(body).encode() if body is not None else None
        connection.request(method, path, body=payload, headers=headers)
        response = connection.getresponse()
        content = response.read().decode() if response else ""
        if response.status not in (200, 204):
            raise RuntimeError(f"Firecracker {method} {path} failed: {response.status} {content}")
        return json.loads(content) if content else {}

    def put(self, path: str, body: Any) -> dict:
        return self._request("PUT", path, body)

    def patch(self, path: str, body: Any) -> dict:
        return self._request("PATCH", path, body)

    def configure_boot(self, kernel_image: Path, boot_args: str = "console=ttyS0 reboot=k panic=1 pci=off") -> None:
        self.put("/boot-source", {"kernel_image_path": str(kernel_image), "boot_args": boot_args})

    def configure_rootfs(self, rootfs_path: Path) -> None:
        self.put(
            "/drives/rootfs",
            {"drive_id": "rootfs", "path_on_host": str(rootfs_path), "is_root_device": True, "is_read_only": False},
        )

    def set_machine(self, vcpus: int = 1, mem_size_mib: int = 256) -> None:
        self.put("/machine-config", {"vcpu_count": vcpus, "mem_size_mib": mem_size_mib, "ht_enabled": False})

    def start_instance(self) -> None:
        self.put("/actions", {"action_type": "InstanceStart"})
