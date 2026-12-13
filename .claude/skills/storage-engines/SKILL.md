---
name: storage-engines
description: Diagnose read/write amplification and durability in B-tree- or LSM-based storage with WAL and compaction behavior. Use when evaluating an engine, debugging write stalls or promising crash-safe storage.
---

# Lesson 9 — Understand the engine before tuning storage

[Video lesson at 13:09](https://www.youtube.com/watch?v=v3yiCJl77U8&t=789s). LSM and B-tree are not alternative names for WAL: both kinds of systems can log writes; exact guarantees depend on settings and acknowledgment semantics.

1. Identify the actual database/engine and version, access pattern (random point lookup, range scan, sustained inserts/updates, deletes), record size and growth. Check what “durable after success” means for process crash versus machine/power failure and replicas.
2. For a B-tree-based index, consider ordered lookup, page writes and maintenance; for an LSM-based store, consider buffered writes, sorted files, compaction, read/space amplification and stalls. Avoid a blanket “LSM is faster for writes” claim without representative measurements.
3. Inspect WAL, flush/sync policies, checkpoint/recovery and retention; a log present on disk but not synced may not survive a power failure. Model backup and restore separately from crash recovery.
4. Measure latency tails during compaction and recovery time after a crash using safe test data; simulate failure only in an isolated environment. Verify acknowledged data matches the documented durability configuration. For a managed service, verify the provider's exposed guarantees instead of inferring its internal engine.
5. Change engine or knobs only when measured workload and durability requirements justify the migration and operational burden. Document a rollback and data verification plan.

**Deliverable:** workload shape, chosen engine behavior with actual durability configuration, measured p95/p99 and recovery results, and a justified tuning or no-change decision.

References: [PostgreSQL WAL](https://www.postgresql.org/docs/current/wal-intro.html), [PostgreSQL B-tree](https://www.postgresql.org/docs/current/btree.html), [RocksDB overview](https://github.com/facebook/rocksdb/wiki/RocksDB-Overview), [RocksDB basic operations](https://github.com/facebook/rocksdb/wiki/Basic-Operations).
