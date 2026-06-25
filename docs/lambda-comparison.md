# Lambda Comparison

This project explores the tradeoffs between container-based and microVM-based serverless hosting.

## Container vs MicroVM

| Dimension | Container | MicroVM |
| --- | --- | --- |
| Startup latency | low | low-to-medium |
| Isolation | process boundaries | hardware-backed virtualization |
| Attack surface | larger | smaller |
| Compatibility | native Linux | guest OS boot required |
| Runtime flexibility | easy | moderate |

## Why microVM for this project

Firecracker lets us build a service with stronger isolation than containers while still being much lighter than a full traditional VM. That makes it a compelling design for a Lambda-like runtime that values security and predictable performance.

## Use cases

- multi-tenant function execution
- untrusted code execution
- serverless workloads needing better sandboxing
- snapshot-optimized cold start benchmarks
