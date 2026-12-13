# Source map and rights

This repository contains original instructions inspired by the *topics* in [Eric Tech's video, “Give Me 16 Minutes, I'll Give You 1000+ Hours of System Design Knowledge”](https://www.youtube.com/watch?v=v3yiCJl77U8). It does not reproduce the video's transcript or any books. Chapter starts below follow the video outline; a [third-party transcript](https://sozai.app/transcript/system-design-knowledge-in-16-minutes/) was used only to disambiguate topics. If chapter labels change, update this map before renaming a skill.

| Chapter start | Skill | Additional primary references |
| --- | --- | --- |
| [2:27](https://www.youtube.com/watch?v=v3yiCJl77U8&t=147s) | `system-basics` | [MDN HTTP overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview) |
| [3:42](https://www.youtube.com/watch?v=v3yiCJl77U8&t=222s) | `design-qualities` | [AWS Well-Architected definitions](https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html), [Google SRE SLOs](https://sre.google/sre-book/service-level-objectives/) |
| [5:51](https://www.youtube.com/watch?v=v3yiCJl77U8&t=351s) | `failure-modes` | [Google SRE cascading failures](https://sre.google/sre-book/addressing-cascading-failures/), [AWS retry guidance](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) |
| [6:58](https://www.youtube.com/watch?v=v3yiCJl77U8&t=418s) | `safe-delivery` | [Google SRE canaries](https://sre.google/workbook/canarying-releases/) |
| [7:54](https://www.youtube.com/watch?v=v3yiCJl77U8&t=474s) | `scale-on-demand` | [Azure scale-out](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/scale-out), [cache-aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside), [queue-based load leveling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling) |
| [9:17](https://www.youtube.com/watch?v=v3yiCJl77U8&t=557s) | `data-model-choice` | [PostgreSQL data types](https://www.postgresql.org/docs/current/datatype.html), [MongoDB data modeling](https://www.mongodb.com/docs/manual/data-modeling/) |
| [10:44](https://www.youtube.com/watch?v=v3yiCJl77U8&t=644s) | `transactions-concurrency` | [PostgreSQL transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html), [transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) |
| [12:02](https://www.youtube.com/watch?v=v3yiCJl77U8&t=722s) | `query-indexes` | [PostgreSQL indexes](https://www.postgresql.org/docs/current/indexes.html), [EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html) |
| [13:09](https://www.youtube.com/watch?v=v3yiCJl77U8&t=789s) | `storage-engines` | [PostgreSQL WAL](https://www.postgresql.org/docs/current/wal-intro.html), [RocksDB wiki](https://github.com/facebook/rocksdb/wiki) |
| [14:37](https://www.youtube.com/watch?v=v3yiCJl77U8&t=877s) | `specialized-data-stores` | [PostgreSQL full-text search](https://www.postgresql.org/docs/current/textsearch.html), [Elasticsearch docs](https://www.elastic.co/docs/reference/elasticsearch), [ClickHouse docs](https://clickhouse.com/docs/en/intro) |
| [15:25](https://www.youtube.com/watch?v=v3yiCJl77U8&t=925s) | `service-boundaries` | [Azure design for evolution](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/design-for-evolution), [Protocol Buffers compatibility](https://protobuf.dev/programming-guides/proto3/#updating) |

## Deeper reading

- [*Designing Data-Intensive Applications*, 2nd edition (publisher)](https://www.oreilly.com/library/view/designing-data-intensive/9781098119058/) is a recommended book for reliability, data models, transactions and distributed systems. Check its actual edition and access terms; do not assume the book is free to copy or ingest.
- [Google's SRE book](https://sre.google/sre-book/table-of-contents/) and [SRE Workbook](https://sre.google/workbook/table-of-contents/) are free to read online; link to relevant chapters, do not republish their text.
- [SystemDesignArchitecture](https://github.com/ajaydubey777/SystemDesignArchitecture) is a reading list and contains unlicensed PDFs and archives: **do not download, extract or redistribute them**. Follow links to original sources and inspect their terms individually.
- [book-to-skill](https://github.com/virgiliojr94/book-to-skill) offers a method for outline-first, provenance-aware skill writing, not a license to convert and publish third-party books. We did not import its code, transcripts, or generated content.

The system-design advice here is vendor- and language-neutral. For an implementation, check the project's exact framework and database version against that project's current documentation; a link in this map is a reading lead, not a substitute for testing a real workload.
