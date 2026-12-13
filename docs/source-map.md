# Reading guide and rights

Each skill contains original, practical instructions for a system-design decision. Use the links below to check underlying concepts against primary documentation. This repository does not reproduce books or other authors' work.

| Skill | Primary references |
| --- | --- |
| `project-intake` | [AWS Well-Architected definitions](https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html), [Google SRE Workbook SLOs](https://sre.google/workbook/implementing-slos/) |
| `system-basics` | [MDN HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview) |
| `design-qualities` | [AWS Well-Architected definitions](https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html), [Google SRE SLOs](https://sre.google/sre-book/service-level-objectives/) |
| `failure-modes` | [Google SRE cascading failures](https://sre.google/sre-book/addressing-cascading-failures/), [AWS retry guidance](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) |
| `safe-delivery` | [Google SRE canaries](https://sre.google/workbook/canarying-releases/) |
| `scale-on-demand` | [Azure scale-out](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/scale-out), [cache-aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside), [queue-based load leveling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling) |
| `data-model-choice` | [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html), [MongoDB data modeling](https://www.mongodb.com/docs/manual/data-modeling/) |
| `transactions-concurrency` | [PostgreSQL transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html), [transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) |
| `query-indexes` | [PostgreSQL indexes](https://www.postgresql.org/docs/current/indexes.html), [EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) |
| `storage-engines` | [PostgreSQL WAL](https://www.postgresql.org/docs/current/wal-intro.html), [RocksDB overview](https://github.com/facebook/rocksdb/wiki/RocksDB-Overview) |
| `specialized-data-stores` | [PostgreSQL full-text search](https://www.postgresql.org/docs/current/textsearch.html), [Elasticsearch refresh behavior](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/refresh-parameter), [ClickHouse MergeTree](https://clickhouse.com/docs/engines/table-engines/mergetree-family/mergetree) |
| `service-boundaries` | [Azure microservices data considerations](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/data-considerations), [Protocol Buffers compatibility](https://protobuf.dev/programming-guides/proto3/#updating) |

## Deeper reading

- [*Designing Data-Intensive Applications*, 2nd edition (publisher)](https://www.oreilly.com/library/view/designing-data-intensive/9781098119058/) is a recommended book for reliability, data models, transactions and distributed systems. Check its actual edition and access terms; do not assume the book is free to copy or ingest.
- [Google's SRE book](https://sre.google/sre-book/table-of-contents/) and [SRE Workbook](https://sre.google/workbook/table-of-contents/) are free to read online; link to relevant chapters, do not republish their text.
- [SystemDesignArchitecture](https://github.com/ajaydubey777/SystemDesignArchitecture) is a reading list and contains unlicensed PDFs and archives: **do not download, extract or redistribute them**. Follow links to original sources and inspect their terms individually.
- [book-to-skill](https://github.com/virgiliojr94/book-to-skill) offers a method for outline-first, provenance-aware skill writing, not a license to convert and publish third-party books. We did not import its code or generated content.

The system-design advice here is vendor- and language-neutral. For an implementation, check the project's exact framework and database version against that project's current documentation; a link in this guide is a reading lead, not a substitute for testing a real workload.
