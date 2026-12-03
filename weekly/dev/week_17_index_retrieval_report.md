# Dev — Week 17: indexing and retrieval speed

**Window:** 30 November–6 December 2026  
**Scope:** local embedding-index performance validation

The benchmark in `week_17_index_retrieval_benchmark.py` exercises the same
`TranscriptRepository.accept()` and `EmbeddingRepository.search()` path used
by the offline backend. It builds a deterministic transcript corpus, checks
that semantic retrieval returns the expected cited segment, and reports:

- elapsed indexing time and segments per second;
- median and maximum search latency across repeated queries.

Run it from the repository root after installing the backend development
requirements:

```powershell
python weekly/dev/week_17_index_retrieval_benchmark.py
python weekly/dev/week_17_index_retrieval_benchmark.py --segments 1000 --queries 25
```

Interpret results only as local SQLite / `hashing-v1` baseline measurements.
They do not validate provider embeddings, PostgreSQL `pgvector`, concurrent
traffic, or production capacity; those require the Week 18–19 optimization
and provider validation work.

## Baseline captured 3 December 2026

Using the project virtual environment on the local development machine:

| Corpus | Queries | Index rate | Median search | Maximum search |
| --- | ---: | ---: | ---: | ---: |
| 250 segments | 15 | 2,803.90 segments/s | 66.873 ms | 97.429 ms |
| 1,000 segments | 25 | 2,873.35 segments/s | 257.279 ms | 305.929 ms |

The retrieval check returned `benchmark-segment-00000` for every query. The
approximately linear growth in local search time is expected for the current
SQLite JSON-vector fallback, which scores every current revision in Python.
The Week 18 scale task should establish an optimization target before changing
this behavior; this week records the baseline rather than treating it as a
production SLA.
