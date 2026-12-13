---
name: service-boundaries
description: Choose modular monolith or independent services and safe API/message contracts. Use when splitting a growing application, integrating separate teams, changing REST/gRPC schemas or adding asynchronous communication.
---

# Lesson 11 — Split by ownership, not by fashion

[Video lesson at 15:25](https://www.youtube.com/watch?v=v3yiCJl77U8&t=925s). Keep local transactions and simple deployment when one deployable can meet the requirements; separate services only for evidenced independent ownership, scaling or reliability needs.

1. Inspect module ownership, deployment cadence, cross-module transactions, shared tables and call graph. Identify one boundary where independent changes matter, not a per-table service map. Refactor coupling **inside the app** before making a network call.
2. For a service extraction, specify data ownership (no unsupervised shared writes), auth between services, deadline/timeout, failure mode, idempotency, tracing and how a caller reconciles partial completion. Do not promise atomic transactions across independently owned services without an explicit coordination design.
3. Choose communication from real needs: in-process calls for one deployable; HTTP/REST for broad compatibility; gRPC when the ecosystem and measured need justify schema/tooling; queue/event for work that may complete later. A queue is not a free replacement for a synchronous response. Document versioned semantics for each contract.
4. During a rolling rollout, test old producer/new consumer and new producer/old consumer, including optional/missing fields. With Protocol Buffers, do not reuse field numbers; reserve removed numbers and names. Unknown fields may not survive JSON round trips, so verify the actual gateway.
5. Migrate one slice at a time with contract tests, staged deploy and a data migration/rollback path. Compare latency, errors, operational load and team change rate before/after; if the extraction does not improve an actual constraint, keep the modular monolith.

**Deliverable:** boundary diagram, data/contract ownership, old/new compatibility matrix, failure and rollback plan, and the smallest test that demonstrates safe coexistence.

References: [Azure microservices data considerations](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/data-considerations), [Azure API design](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/api-design), [Protocol Buffers schema evolution](https://protobuf.dev/programming-guides/proto3/#updating).
