#!/usr/bin/env bash
set -euo pipefail

IFNAME="fc-tap0"
ADDRESS="172.16.0.1/24"

if [[ $(uname) != "Linux" ]]; then
  echo "TAP device setup requires Linux." >&2
  exit 1
fi

sudo ip tuntap add dev "$IFNAME" mode tap user "$USER"
sudo ip link set "$IFNAME" up
sudo ip addr add "$ADDRESS" dev "$IFNAME"

echo "Created TAP device $IFNAME with address $ADDRESS"
