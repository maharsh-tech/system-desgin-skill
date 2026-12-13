---
name: project-intake
description: Turn a new product idea, bootstrap repository or large feature request into a buildable, production-minded plan. Use when choosing architecture or starting implementation with unclear requirements, users or operational constraints.
---

# Project intake: ask like a product engineer, design like an operator

For a real project, not a system-design interview. Explore only decisions that could change the implementation; do not make the user sit through a generic questionnaire.

1. **Inspect first.** For an existing repo, read the README, package/lockfiles, application entry points, schemas/migrations, API contracts, tests, deployments and conventions that exist. Record what is known, what is unknown and what must remain compatible. For an empty repo, say it is greenfield. Never treat missing evidence as an architectural requirement.
2. **Clarify the product.** Ask who the primary users are, their top action and the failure that would make the product unusable. Ask whether this is a prototype, a small live product or an already-running service. These answers determine whether to optimize for time-to-first-user or migration safety.
3. **Ask at most 3-5 blocking questions in the first round.** Choose from consequences, not a fixed list: is data sensitive or regulated; who owns identities and permissions; what must stay correct under concurrent writes; how much data/traffic exists **now** and what growth is evidenced; acceptable downtime/data loss; budget and operations ownership; external providers or contractual constraints. Include an explicit recommendation and the decision each answer changes. If a question can wait, document an assumption and proceed. If the user cannot answer, use a conservative, reversible default, label it, and do not invent numbers.
4. **Trace a real user journey.** Define a request/event flow from client to API/domain logic to state/external dependencies to response, then enumerate authorization, error, timeout, retries and idempotency at trust boundaries. For each important journey, name a measurable success signal. Consult `system-basics`, `design-qualities`, `failure-modes` or another relevant skill only when its problem actually appears.
5. **Propose the smallest complete architecture.** Prefer the existing stack and conventions; for a new product, start with a deployable app and a durable datastore when needed, not microservices/queues/caches by default. Explicitly state trade-offs, migration triggers, how to operate and recover, and an approximate cost driver, without claiming a provider price you did not verify. Record a brief ADR for an irreversible choice.
6. **Build, don't stop at diagrams.** Produce a short implementation slice with files/modules to touch (callers, tests, fixtures, config, docs), security/data boundary checks, a verification step for happy path and one failure or concurrency path, deployment and rollback notes. Implement only if asked; run actual tests when the environment allows. State untested claims honestly.

**Output:** a 1-paragraph product goal; known facts versus assumptions; only the blocking questions; a recommended minimal design with one alternative and why it loses *now*; a prioritized implementation/verification/rollback checklist. If the user already gave enough context, skip the questions and act.

**Example:** For a paid booking app, ask whether overselling is acceptable and who processes payment before choosing transaction/hold/idempotency behavior. For a read-only catalog MVP, don't ask about sharding, event buses or multi-region failover.

Further reading: [Google's SRE Workbook on SLOs](https://sre.google/workbook/implementing-slos/) and [AWS Well-Architected definitions](https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html). Additional sources: [repository reading guide](https://github.com/maharsh-tech/system-desgin-skill/blob/main/docs/source-map.md).
