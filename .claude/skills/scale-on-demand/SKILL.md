---
name: scale-on-demand
description: Diagnose actual throughput or latency bottlenecks and choose between optimization, vertical scaling, load balancing, caching, queues, replication or partitioning. Use when a real product slows down, grows, or needs a documented capacity plan.
---

# Lesson 5 — Scale the bottleneck you measured

[Video lesson at 7:54](https://www.youtube.com/watch?v=v3yiCJl77U8&t=474s). Adding components before identifying a limit usually adds cost and new failure modes.

1. Baseline peak and sustained request rate, p95/p99 latency, error rate, CPU/memory, database query plans/connections, queue depth and cost. If traffic is hypothetical, mark estimates and start with the cheapest deployment that can be observed.
2. Reproduce the bottleneck with representative data and safe load; distinguish an N+1 query or missing index from app saturation. Fix waste first. Try vertical resources before distributed machinery if the limits and availability target allow it.
3. Add multiple stateless instances and a load balancer only when measured capacity or availability requires it; define readiness, session state and graceful drain. Read replicas may improve read throughput but introduce lag and do not replace backup or make writes scalable.
4. Cache only repeat reads whose staleness is acceptable; define key scope, invalidation/TTL, cold-start traffic and behavior when cache is down. Do not cache authorization decisions or sensitive cross-tenant data without a correctness and isolation design.
5. Use an async queue only if callers can wait for completion and burst smoothing is needed; bound backlog, protect downstream capacity, make consumers idempotent and monitor dead letters. Partition/shard only after a single datastore's limits are demonstrated; choose keys for the actual access pattern, plan hot spots and migration.
6. Run the same load test after the smallest change; compare user latency, success rate, resource saturation and operational cost. Check recovery under an unavailable dependency; do not direct unsafe load at production.

**Deliverable:** baseline → identified bottleneck → one change → measured result, plus the next evidence threshold for more complexity. Example: video metadata requests that saturate one SQL query need a query/index fix before more streaming servers.

References: [Azure scale-out principles](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/scale-out), [Azure cache-aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside), [Azure queue-based load leveling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling).
