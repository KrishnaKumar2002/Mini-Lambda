#!/usr/bin/env bash
set -euo pipefail

if [[ $(uname) != "Linux" ]]; then
  echo "This setup script requires Linux with KVM." >&2
  exit 1
fi

if [[ ! -c /dev/kvm ]]; then
  echo "/dev/kvm not available. Confirm KVM is enabled or load the kernel module." >&2
  exit 1
fi

if ! command -v firecracker >/dev/null 2>&1; then
  echo "firecracker binary not found. Install Firecracker from https://github.com/firecracker-microvm/firecracker." >&2
  exit 1
fi

sudo setfacl -m u:$USER:rw /dev/kvm
sudo setfacl -m u:$USER:rw /var/run/firecracker.sock 2>/dev/null || true

echo "KVM available and firecracker is installed."
