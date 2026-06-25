# Firecracker Notes

## Why Firecracker

Firecracker is a lightweight virtualization runtime designed for microVM workloads. It is intentionally smaller than traditional hypervisors, making it a strong fit for serverless and short-lived functions.

### Advantages

- small attack surface
- fast boot time
- built for cloud workloads
- good integration with Linux KVM

## Key Firecracker concepts

- API socket: HTTP over Unix domain socket for control-plane operations
- boot source: kernel image and command line
- drive resources: root devices and additional block devices
- machine config: vCPU count, memory size, topology
- actions: instance lifecycle operations such as `InstanceStart`

## Implementation approach

1. build or download a Linux kernel image for the guest
2. create a minimal rootfs with Python and the guest runtime
3. launch Firecracker with `--api-sock`
4. configure boot source, drives, machine, and network
5. start the instance and communicate through serial or guest agents

## Production considerations

- use cgroups and sandboxing on the host for additional resource limits
- apply `seccomp` policies to guest creation where possible
- isolate network access with TAP devices or disable networking entirely
- snapshot pre-warmed VMs for low-latency function delivery
