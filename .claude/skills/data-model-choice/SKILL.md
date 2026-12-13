---
name: data-model-choice
description: Select relational, document or other data models from actual access patterns, consistency needs and ownership boundaries. Use when starting a schema, changing database, or deciding whether SQL or NoSQL fits a production feature.
---

# Lesson 6 — Choose a data model before a database brand

[Video lesson at 9:17](https://www.youtube.com/watch?v=v3yiCJl77U8&t=557s). “SQL vs NoSQL” is not a performance or transaction guarantee; products differ.

1. Inspect existing datastore and version, domain objects, sample reads/writes, relationships, expected sizes and who owns each piece of data. Ask which invariant must be enforced across records and what stale/partial data a user could tolerate.
2. Sketch real access paths: join across independently changing entities, lookup by id, aggregate, search and update. For connected entities with constraints and complex query needs, try the existing relational database first. For objects read and updated together, a document representation may reduce joins; check document growth limits, update contention and duplicated data.
3. Specify primary/foreign key, uniqueness, validation and deletion semantics where correctness depends on them. Don't encode financial correctness solely in a client or a cache. Document stores can offer transactions, and SQL engines may store JSON; check the actual product's capabilities rather than using category stereotypes.
4. Choose one system of record; add a second datastore only when a measured query/feature need outweighs syncing, operational and recovery costs. Plan migration/backfill, dual-read validation and rollback before replacing a running store.
5. Verify representative queries with realistic data and run concurrent writes against an invariant (e.g., two users trying to reserve the last seat). Check a deletion and growth limit; measure query and write behavior, not generic vendor benchmarks.

**Deliverable:** sample entity/relationship sketch, two example queries, one invariant, chosen datastore with alternative and migration/verification path. Route concurrent update behavior to `transactions-concurrency` and search/analytics needs to `specialized-data-stores`.

References: [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html), [MongoDB data modeling](https://www.mongodb.com/docs/manual/data-modeling/), [MongoDB transactions](https://www.mongodb.com/docs/manual/core/transactions/).
