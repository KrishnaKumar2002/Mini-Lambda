# Architecture

mini-lambda-runtime follows a clean separation between the API, scheduling layer, VM lifecycle control, and guest runtime.

## Logical components

- `api/`: HTTP gateway and request models
- `vm_manager/`: Firecracker lifecycle, snapshot, and networking control
- `guest/`: code execution harness that runs inside the microVM
- `rootfs/`: build artifacts for the guest disk image
- `benchmarks/`: performance validation for cold starts and restore latency

## Sequence diagram

```mermaid
sequenceDiagram
    participant Client
    participant API
    participant Scheduler
    participant Manager
    participant Firecracker
    participant Guest

    Client->>API: POST /invoke
    API->>Scheduler: schedule execution
    Scheduler->>Manager: create or reuse VM
    Manager->>Firecracker: configure and start instance
    Firecracker->>Guest: boot guest runtime
    Guest->>Guest: execute user code
    Guest-->>Manager: send logs/output
    Manager-->>API: return response
    API-->>Client: stdout/stderr/duration
```

## Deployment topology

- The API runs as a single FastAPI process.
- The scheduler allocates or recycles microVMs.
- Firecracker receives configuration over a Unix socket.
- The guest filesystem is prepared as a rootfs image mounted as the VM root disk.

## Design principles

- keep the public API small and deterministic
- isolate untrusted workloads inside minimal microVMs
- favor explicit lifecycle operations over opaque state
- benchmark each optimization step as a separate milestone
