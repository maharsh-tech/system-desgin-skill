---
name: query-indexes
description: Design and verify database indexes against real slow queries and write workloads. Use when filtering, sorting or pagination is slow, or when a migration proposes adding or dropping indexes.
---

# Lesson 8 — An index is a workload trade-off

[Video lesson at 12:02](https://www.youtube.com/watch?v=v3yiCJl77U8&t=722s). Start with the SQL and observed query plan, not an index for every column.

1. Inspect existing indexes, table sizes, query predicates, ordering, pagination and current latency at representative data volume. Capture an `EXPLAIN`/query plan **before** making a change. Don't run an expensive `EXPLAIN ANALYZE` on a production mutation without a safe replica or transaction plan.
2. Identify one useful access path: equality filter, selective range, join key or sort. For composite indexes, order columns for real predicates and verify the planner's behavior; expression/partial indexes need matching query predicates. Do not assert universal “leftmost only” behavior across engines.
3. Estimate write and storage cost, uniqueness implications, selectivity and migration impact. A covering/index-only scan can still fetch table pages in a write-heavy PostgreSQL table. Prefer the smallest index set that supports important queries.
4. Create the migration using the current database/version's online or concurrent index build capabilities where available; check locks, disk, rollback and old consumers. Do not drop an index solely because it looks redundant in one query.
5. Re-run the same plan and benchmark with realistic volume; compare p95 read latency, write throughput and index size. Include a regression test for filtering/sorting/pagination semantics, not just plan text.

**Deliverable:** query + before/after plan and latency, chosen index and expected write/space cost, migration/rollback notes. If the query is already fast, explain why no index is needed.

References: [PostgreSQL index overview](https://www.postgresql.org/docs/current/indexes.html), [multicolumn behavior](https://www.postgresql.org/docs/current/indexes-multicolumn.html), [index-only scans](https://www.postgresql.org/docs/current/indexes-index-only-scans.html), [EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html).
