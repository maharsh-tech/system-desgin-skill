---
name: specialized-data-stores
description: Decide whether a real product needs full-text search, time-series storage or an analytics column store rather than its primary database. Use when implementing search, metrics retention or analytical queries and assessing sync/freshness costs.
---

# Lesson 10 — Match the database to the query, not the hype

[Video lesson at 14:37](https://www.youtube.com/watch?v=v3yiCJl77U8&t=877s). Try the current database's native search/aggregates first if they meet quality, latency and cost needs.

1. Gather real searches/queries, data size, write rate, result freshness, retention, tenancy and access controls. Separate transactional source-of-truth needs from derived search/analytics views.
2. Search: test relevance, stemming/filtering and pagination with native full-text search before introducing a separate index. If a dedicated search system wins, define refresh lag, reindex strategy, authorization filtering and what a user sees immediately after writing; indexing success may precede search visibility.
3. Time series: define sampling/granularity, out-of-order and late data, retention, downsampling, cardinality and query windows. Check raw data won't expire before rollups and recovery finish.
4. Analytics: consider columnar scans for aggregates over many rows, but verify insert latency, update semantics and uniqueness. A specialized column-store primary key is not necessarily a uniqueness constraint.
5. For any new store, document write path, failure/replay/reconciliation, backfill and deletion propagation (especially user erasure). Test source and index divergence or a replay after an outage, plus a cross-tenant query.

**Deliverable:** one representative query with before/after latency and relevance/correctness, freshness requirement, source-of-truth ownership, reconciliation/retention plan and an explicit choice to keep or add a store. Don't deploy three stores for three hypothetical queries.

References: [PostgreSQL full-text search](https://www.postgresql.org/docs/current/textsearch.html), [Elasticsearch refresh semantics](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/refresh-parameter), [InfluxDB downsampling](https://docs.influxdata.com/influxdb/v2/process-data/common-tasks/downsample-data/), [ClickHouse MergeTree](https://clickhouse.com/docs/engines/table-engines/mergetree-family/mergetree).
