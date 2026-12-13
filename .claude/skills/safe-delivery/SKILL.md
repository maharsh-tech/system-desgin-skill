---
name: safe-delivery
description: Ship product changes safely through staging, backward-compatible migrations, gradual rollout, monitoring and rollback. Use when planning a deployment, changing schemas or behavior, or making production releases reversible.
---

# Lesson 4 — Delivery is part of the architecture

[Video lesson at 6:58](https://www.youtube.com/watch?v=v3yiCJl77U8&t=418s). A safe release changes a small blast radius, observes user outcomes and can stop without corrupting state.

1. Identify what changes: app, database schema/data, API contract, background job, config, mobile client or third-party service. Check existing release and rollback mechanism, production metrics and on-call owner before suggesting a new pipeline.
2. Exercise a representative workflow in tests and staging. For schema changes while old and new versions coexist, expand first (add compatible schema), deploy code tolerant of both shapes, migrate/backfill safely, then contract only after old consumers are gone. A code rollback cannot automatically undo destructive writes or migrations.
3. Choose a controlled rollout supported by the actual platform (canary, percentage flag, one instance or manual small batch). Compare old/new cohorts on user-facing errors, latency and correctness, not just healthy processes. Define a decision point and a human owner for stopping rollout; never invent a universal threshold without a baseline.
4. Before release, write: preflight checks, deploy order, monitored indicators, rollback steps, data recovery/forward-fix if rollback is unsafe and communication path. For a small app, a tested single-instance rollback and backup may beat a complex canary service.
5. Rehearse the expected rollback (or forward fix for irreversible data changes) in a nonproduction environment. Verify an older consumer can still read/write after a new producer deploys; include one failure-path test and a post-release smoke check.

**Deliverable:** a release checklist with explicit pause/rollback criteria, version-compatibility window and verified outcome. Never execute a real production rollout or destructive migration without the user's authorization.

References: [Google SRE Workbook canary releases](https://sre.google/workbook/canarying-releases/), [Google SRE monitoring](https://sre.google/sre-book/monitoring-distributed-systems/), [Azure design for evolution](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/design-for-evolution).
