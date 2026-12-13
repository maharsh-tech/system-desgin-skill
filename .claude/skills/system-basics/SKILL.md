---
name: system-basics
description: Map an application's actual client-to-API-to-database request flow before building or debugging it. Use when bootstrapping a product, adding an endpoint or explaining where state, authentication and failure handling belong.
---

# Lesson 1 — The basic system, traced through a real request

[Video lesson at 2:27](https://www.youtube.com/watch?v=v3yiCJl77U8&t=147s). The user → server → database picture is a starting model, not a prescription that every request must query a database.

1. Read the app's actual entry point, routing/auth middleware, service/domain code, persistence calls and API response shape. In a new repo, ask what first user action must work and what state must survive a restart. Distinguish client state from server-owned durable state.
2. Draw one concrete read and one write path with inputs, validation, authorization, effects, response status, dependency failure and the point where the user learns success. Include browser, proxy/CDN, worker or external service only if used.
3. Put validation and authorization on the server/trust boundary; never trust client roles or prices. Decide whether the requested operation has to be synchronous before suggesting a queue. Avoid putting network or database access in a handler that cannot report errors.
4. Implement along the repo's existing boundaries, preserving API callers and schema compatibility. Only add new layers where a current problem needs them.
5. Verify a successful request and one unauthorized, invalid or dependency-failure request; assert that failed writes do not claim success. If an external dependency is unavailable, test through a local stub and say what that does not prove.

**Deliverable:** a compact request-flow diagram or numbered sequence, identified trust and failure boundaries, the files to change, and a tested success/failure path. **Escalate** to `transactions-concurrency` for state changes that must be atomic, `failure-modes` for unstable dependencies or `service-boundaries` for independent deploys. Do not introduce load balancers, replication or caching just because the diagram has three boxes.

References: [MDN HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview); [source map](https://github.com/maharsh-tech/system-desgin-skill/blob/main/docs/source-map.md).
