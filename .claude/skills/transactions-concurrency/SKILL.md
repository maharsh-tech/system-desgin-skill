---
name: transactions-concurrency
description: Protect multi-step writes and business invariants from partial failures and concurrent users. Use when implementing bookings, balances, inventory, duplicate payments or any read-then-write flow that must be correct under contention.
---

# Lesson 7 — Correctness under concurrent writes

[Video lesson at 10:44](https://www.youtube.com/watch?v=v3yiCJl77U8&t=644s). Atomicity alone does not prevent every race: define the invariant first, then pick constraints, isolation or locks.

1. Read the actual schema, transaction boundaries, isolation level, write path, retries and any external side effects. State an invariant in testable form (e.g. no two confirmed bookings for the same seat; balance must not go below zero).
2. Prefer a database constraint or one atomic conditional update where it expresses the invariant. Use a short transaction for multi-statement writes; choose row locking, optimistic version checking or serializable isolation based on the database's documented behavior and contention. Don't assume `SELECT` followed by `UPDATE` is safe without coordination.
3. On serialization or deadlock failure, retry the **whole** read/decide/write transaction within a bound if safe. Keep slow external calls outside database transactions; when a remote side effect must be coordinated, design idempotency and reconciliation instead of claiming a single local transaction covers the network.
4. Represent success only after durable commit; surface conflicts to the caller. Confirm what an acknowledged write means under the chosen datastore's durability settings. Avoid automatic retries that repeat a charge or email.
5. Test two or more concurrent actors on the same record, forced rollback after an intermediate write, and a retry/duplicate request. Assert the invariant and absence of false success. Use the product's actual DB version/isolation behavior, not generic ACID slogans.

**Deliverable:** invariant, transaction scope, concurrency mechanism, retry/side-effect policy and an executable test demonstrating the race is prevented. If the app doesn't need a cross-record invariant, don't add distributed transactions.

References: [PostgreSQL transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html), [isolation levels](https://www.postgresql.org/docs/current/transaction-iso.html), [explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html), [MongoDB transactions](https://www.mongodb.com/docs/manual/core/transactions/).
