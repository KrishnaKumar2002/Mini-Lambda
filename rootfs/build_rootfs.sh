#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUTPUT_DIR="$SCRIPT_DIR"
ROOTFS_IMAGE="$OUTPUT_DIR/rootfs.ext4"
ROOTFS_TAR="$OUTPUT_DIR/rootfs.tar"
ROOTFS_DIR="$OUTPUT_DIR/rootfs-root"

rm -rf "$ROOTFS_DIR" "$ROOTFS_IMAGE" "$ROOTFS_TAR"
mkdir -p "$ROOTFS_DIR"

docker build -f "$SCRIPT_DIR/Dockerfile" -t mini-lambda-rootfs "$SCRIPT_DIR"
mkdir -p "$ROOTFS_DIR"

docker run --rm --name mini-lambda-rootfs-build mini-lambda-rootfs tar -C / -cf /tmp/rootfs.tar .
docker create --name mini-lambda-rootfs-container mini-lambda-rootfs
mkdir -p "$ROOTFS_DIR"
docker cp mini-lambda-rootfs-container:/tmp/rootfs.tar "$ROOTFS_TAR"
docker rm mini-lambda-rootfs-container

truncate -s 1G "$ROOTFS_IMAGE"
mkfs.ext4 -F "$ROOTFS_IMAGE"
mkdir -p /tmp/mini-lambda-rootfs
sudo mount -o loop "$ROOTFS_IMAGE" /tmp/mini-lambda-rootfs
sudo tar -C /tmp/mini-lambda-rootfs -xf "$ROOTFS_TAR"
sudo umount /tmp/mini-lambda-rootfs
rm -rf /tmp/mini-lambda-rootfs

echo "Built rootfs image: $ROOTFS_IMAGE"
