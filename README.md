# mini-lambda-runtime

> Lightweight serverless runtime using Firecracker MicroVMs.

mini-lambda-runtime is a systems-focused prototype for building a small AWS Lambda–style platform with low-overhead microVM isolation, fast boot/snapshot semantics, and a clean backend service interface.

## Why this project

This repository is designed to demonstrate modern backend systems and Linux virtualization:

- Firecracker microVM lifecycle management
- isolated guest runtime execution for Python functions
- API-driven scheduling and invocation
- reproducible system setup for Linux/KVM environments
- benchmark-driven cold-start vs. warm/snapshot restore performance

## Architecture

```mermaid
flowchart TD
  Client[Client]
  API[FastAPI Gateway]
  Scheduler[Function Scheduler]
  Manager[MicroVM Manager]
  Socket[Firecracker API Socket]
  MicroVM[MicroVM]
  Guest[Guest Runtime]

  Client --> API
  API --> Scheduler
  Scheduler --> Manager
  Manager --> Socket
  Socket --> MicroVM
  MicroVM --> Guest
```

## Project layout

```text
mini-lambda-runtime/
├── api/
│   ├── main.py
│   ├── routes/invoke.py
│   └── models/invoke.py
├── vm_manager/
│   ├── firecracker.py
│   ├── lifecycle.py
│   ├── network.py
│   ├── scheduler.py
│   └── snapshot.py
├── guest/
│   ├── init.py
│   └── runner.py
├── rootfs/
│   ├── Dockerfile
│   └── build_rootfs.sh
├── scripts/
│   ├── setup_kvm.sh
│   ├── create_tap.sh
│   └── boot_vm.sh
├── benchmarks/
│   ├── cold_start.py
│   └── snapshot_restore.py
├── docs/
│   ├── architecture.md
│   ├── firecracker-notes.md
│   └── lambda-comparison.md
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Getting started

### Prerequisites

- Linux host with KVM enabled
- `firecracker` binary installed and executable
- `python3.11+`
- `docker` for building the guest root filesystem

### Install dependencies

```bash
make install
```

### Build the guest root filesystem

```bash
make build-rootfs
```

```bash
chmod +x rootfs/build_rootfs.sh
./rootfs/build_rootfs.sh
```

### Set up Linux virtualization

```bash
chmod +x scripts/setup_kvm.sh
./scripts/setup_kvm.sh
```

### Boot a test microVM

```bash
chmod +x scripts/boot_vm.sh
./scripts/boot_vm.sh
```

### Run the API locally

```bash
uvicorn api.main:app --host 0.0.0.0 --port 8000 --reload
```

### Invoke a function

```bash
curl -X POST http://127.0.0.1:8000/invoke \
  -H "Content-Type: application/json" \
  -d '{"code":"print(\"hello from vm\")"}'
```

## Milestones

1. Boot a Firecracker microVM manually
2. Execute code inside the guest runtime
3. Add lifecycle isolation and timeout enforcement
4. Implement snapshot restore for fast cold starts
5. Introduce a warm VM pool and scheduling policy

## Benchmarks

| Runtime Mode | Startup |
| --- | --- |
| Full VM Boot | 500ms+ |
| Warm VM | 80ms-120ms |
| Snapshot Restore | 20ms-50ms |

## Future work

- add seccomp-based syscall filtration
- support multi-language guest runtimes
- add Redis / RabbitMQ request queue
- expose Prometheus metrics and observability
- compare against Docker and container-based isolation
