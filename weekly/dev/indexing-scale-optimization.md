# Dev indexing scale optimization (through 10 December 2026)

**Scope:** the offline SQLite / `hashing-v1` retrieval path.

## Evidence and change

The existing baseline recorded 257.279 ms median search latency for 1,000
segments. Repository inspection showed that each local query decoded every
JSON vector and calculated a dense 1,536-value dot product even though the
deterministic hashing embedder produces only a small set of non-zero buckets.

`backend/app/embeddings.py` now retains a bounded, sparse projection of local
vectors. Accepted segments populate that cache; vectors loaded from SQLite are
projected on their first use. Searches still select current revisions from the
database, then score sorted sparse buckets. PostgreSQL continues to use its
existing pgvector query path.

The cache is invalidated after a session is deleted or the fixture repository
is cleared. It is capped at 10,000 entries; when full, it is cleared before a
new projection is retained. The persisted embedding JSON remains unchanged, so
the cache is only an optimization and not a second source of truth.

## Correctness coverage

`backend/tests/test_embeddings_and_summaries.py` now warms local semantic
retrieval, accepts a corrected transcript revision, and verifies that search
returns revision 2 rather than the cached revision 1. This preserves the
revision-aware evidence contract while optimizing the local fallback.

## Validation status

`git diff --check` passed. The repository virtual environment cannot run the
benchmark or pytest because its configured base Python 3.12 executable is
missing from this machine. No post-change timing has been recorded; rerun the
named benchmark in a repaired environment before making a performance claim.

## Follow-up

The SQLite fallback remains a linear candidate scan and is not a production
capacity design. Provider embedding selection, a live PostgreSQL `pgvector`
index, concurrent-load measurement, and a measured performance target remain
separate work.
