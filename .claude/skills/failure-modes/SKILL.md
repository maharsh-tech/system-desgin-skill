---
name: failure-modes
description: Identify and test hardware, software and human failure paths in an existing service or new feature. Use when handling flaky dependencies, incident prevention, retries, timeouts, overload or recovery requirements.
---

# Lesson 3 — Failures are normal; make recovery testable

[Video lesson at 5:51](https://www.youtube.com/watch?v=v3yiCJl77U8&t=351s). Start with the critical user journey and enumerate likely hardware, software, dependency and operator failures, including partial success and corrupted or delayed data.

1. Read current error handling, SDK retry defaults, queue behavior, backups, logs, alerting and deployment history. Ask which operation must never be duplicated or lost, which fallback a user would accept, and who receives an alert.
2. For each dependency, define timeout/deadline, what counts as transient, whether the action is safe to retry and what the caller sees. Avoid retrying permanent errors or non-idempotent side effects. Use bounded retries with backoff and jitter at **one** layer; use SDK behavior when adequate.
3. Isolate a fault only where the blast radius warrants it: resource limits, load shedding, circuit breaking or replicas are tools, not default features. Backups require a tested restore; replicas do not replace backups. Document partial success and compensation or reconciliation where appropriate.
4. Add an actionable user-facing signal and a runbook: symptom, owner, mitigations and rollback/restore. Do not page on every transient error or hide failures behind silent fallbacks.
5. Test at least one realistic fault locally or in a safe environment: dependency timeout, duplicate message, crash between write and acknowledgment, or a bad configuration. Assert no false success, unwanted duplication or data loss, and that recovery works within the stated tolerance. Do not deliberately break production without approval.

**Deliverable:** a short failure-mode table (`fault → user effect → detection → safe response → test`) and only the changes needed for the highest-impact row. Route staged deployment issues to `safe-delivery` and concurrency invariants to `transactions-concurrency`.

References: [Google SRE cascading failures](https://sre.google/sre-book/addressing-cascading-failures/), [Google SRE monitoring](https://sre.google/sre-book/monitoring-distributed-systems/), [AWS Builders' Library on timeouts and retries](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/).
