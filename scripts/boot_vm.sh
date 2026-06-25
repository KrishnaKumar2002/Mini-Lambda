#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOTFS="$SCRIPT_DIR/../rootfs/rootfs.ext4"
KERNEL="$SCRIPT_DIR/../rootfs/vmlinux"
SOCKET="$SCRIPT_DIR/../vm_manager/firecracker.sock"
CONFIG="$SCRIPT_DIR/../vm_manager/fc_config.json"

if [[ ! -f "$ROOTFS" ]]; then
  echo "Missing rootfs image: $ROOTFS" >&2
  exit 1
fi

if [[ ! -f "$KERNEL" ]]; then
  echo "Missing kernel image: $KERNEL" >&2
  exit 1
fi

cat > "$CONFIG" <<EOF
{
  "boot-source": {
    "kernel_image_path": "$KERNEL",
    "boot_args": "console=ttyS0 reboot=k panic=1 pci=off"
  },
  "drives": [
    {
      "drive_id": "rootfs",
      "path_on_host": "$ROOTFS",
      "is_root_device": true,
      "is_read_only": false
    }
  ]
}
EOF

firecracker --api-sock "$SOCKET" &
FC_PID=$!
sleep 1

python3 - <<PY
import json, socket, urllib.request
from pathlib import Path
sock = Path("$SOCKET")
if not sock.exists():
    raise SystemExit("Firecracker socket not created")

class UnixHTTPHandler(urllib.request.HTTPHandler):
    def http_open(self, req):
        return self.do_open(self.connect, req)
    def connect(self, host, timeout=socket._GLOBAL_DEFAULT_TIMEOUT):
        sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        sock.connect("$SOCKET")
        return sock

handler = UnixHTTPHandler()
opener = urllib.request.build_opener(handler)
config = json.load(open("$CONFIG"))
req = urllib.request.Request("http://localhost/boot-source", data=json.dumps(config["boot-source"]).encode(), method='PUT', headers={"Content-Type":"application/json"})
opener.open(req)
req2 = urllib.request.Request("http://localhost/drives/rootfs", data=json.dumps(config["drives"][0]).encode(), method='PUT', headers={"Content-Type":"application/json"})
opener.open(req2)
req3 = urllib.request.Request("http://localhost/machine-config", data=json.dumps({"vcpu_count":1,"mem_size_mib":256,"ht_enabled":false}).encode(), method='PUT', headers={"Content-Type":"application/json"})
opener.open(req3)
req4 = urllib.request.Request("http://localhost/actions", data=json.dumps({"action_type":"InstanceStart"}).encode(), method='PUT', headers={"Content-Type":"application/json"})
opener.open(req4)
print('Firecracker boot configured')
PY

echo "Firecracker launched with PID $FC_PID"
