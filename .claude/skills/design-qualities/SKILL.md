---
name: design-qualities
description: Balance reliability, scalability and maintainability for a real product with measurable user journeys and realistic trade-offs. Use when scoping production requirements, reviewing architecture or deciding which nonfunctional requirements to build first.
---

# Lesson 2 — Define what “production-grade” actually means

[Video lesson at 3:42](https://www.youtube.com/watch?v=v3yiCJl77U8&t=222s). Optimize for the product's users and constraints, not an arbitrary checklist of distributed components.

1. Inspect traffic/usage evidence, on-call/support incidents, tests, deployment path and current bottlenecks. Ask which user journey matters, what a failure costs, current demand and who operates the service; distinguish observed data from projections.
2. **Reliability:** pick one user-visible indicator (availability, successful checkout, playback start, data correctness) and propose a target plus measurement window **with the owner**; do not fabricate 99.9% or promise zero failures. State recovery-time and data-loss tolerances when they drive backups/failover.
3. **Scalability:** estimate the busiest plausible path in requests, reads/writes, storage and cost; measure p95 latency and saturated resource. Scale one proven bottleneck before adding sharding, caches or more services.
4. **Maintainability:** locate ownership boundaries, unsafe coupling, migration/test costs and rollback difficulty. Prefer clear modules, backward-compatible changes and a deploy procedure humans can execute; the cheapest infrastructure can be expensive to maintain.
5. Compare at most two designs against the same constraints; write an ADR with decision, rejected alternative, trade-off, verification signal and a threshold that would justify revisiting it. Include security and accessibility obligations rather than trading them away.
6. Validate with a user-journey test, an observable failure test and a deployment/rollback rehearsal at a scale available to the project. If a load test or SLO cannot be measured yet, explicitly mark it provisional.

**Deliverable:** measurable acceptance conditions (or clearly labeled provisional ones), chosen trade-offs and next verification step. A local MVP can be reliable without microservices; a highly available system can still be wrong or hard to change.

References: [AWS Well-Architected pillars](https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html), [Google SRE SLOs](https://sre.google/sre-book/service-level-objectives/), [SRE Workbook implementation](https://sre.google/workbook/implementing-slos/).
