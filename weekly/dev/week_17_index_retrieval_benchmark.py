"""Measure the local embedding index path used by the offline demo.

This is a repeatable engineering benchmark, not a provider or production
capacity claim.  It intentionally uses the SQLite/hash-vector path that can
run in CI and records both indexing throughput and retrieval latency without
requiring credentials or a running service.

Run from the repository root:

    python weekly/dev/week_17_index_retrieval_benchmark.py
    python weekly/dev/week_17_index_retrieval_benchmark.py --segments 1000 --queries 25
"""

from __future__ import annotations

import argparse
import json
from statistics import median
from time import perf_counter
from pathlib import Path
import sys

# A script launched by path starts with ``weekly/dev`` on sys.path.  Make the
# documented repository-root command work without requiring a package install.
REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from backend.app.database import open_fixture_database
from backend.app.transcript_repository import TranscriptRepository


CREATED_AT = "2026-12-03T09:00:00+00:00"
QUERY_TEXT = "release checklist ownership"


def _accept_segment(repository: TranscriptRepository, number: int) -> None:
    """Store deterministic meeting evidence through the production boundary."""
    text = (
        f"Team member {number} discussed routine planning notes. "
        "Priya owns the release checklist and will confirm it on Friday."
        if number == 0
        else f"Team member {number} discussed routine planning notes and status updates."
    )
    repository.accept(
        event_id=f"benchmark-event-{number}",
        session_id="benchmark-session",
        created_at=CREATED_AT,
        segment_id=f"benchmark-segment-{number:05d}",
        revision=1,
        is_final=True,
        start_ms=number * 1_000,
        end_ms=(number + 1) * 1_000,
        speaker_id="SPEAKER_00",
        text=text,
        asr_confidence=0.99,
    )


def run_benchmark(*, segments: int, queries: int) -> dict[str, float | int | str]:
    """Index deterministic data, then report median semantic-search latency."""
    connection = open_fixture_database()
    repository = TranscriptRepository(connection)
    try:
        index_started = perf_counter()
        for number in range(segments):
            _accept_segment(repository, number)
        index_seconds = perf_counter() - index_started

        query_latencies_ms: list[float] = []
        for _ in range(queries):
            query_started = perf_counter()
            matches = repository.embeddings.search(QUERY_TEXT, top_k=5)
            query_latencies_ms.append((perf_counter() - query_started) * 1_000)
            if not matches or matches[0].segment_id != "benchmark-segment-00000":
                raise RuntimeError("benchmark corpus did not return its expected evidence")

        return {
            "storage": "sqlite",
            "embedder": "hashing-v1",
            "segments": segments,
            "queries": queries,
            "index_seconds": round(index_seconds, 4),
            "index_segments_per_second": round(segments / index_seconds, 2),
            "search_median_ms": round(median(query_latencies_ms), 3),
            "search_max_ms": round(max(query_latencies_ms), 3),
        }
    finally:
        connection.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark the local transcript embedding index.")
    parser.add_argument("--segments", type=int, default=250, help="number of transcript segments to index")
    parser.add_argument("--queries", type=int, default=15, help="number of semantic searches to time")
    arguments = parser.parse_args()
    if arguments.segments < 1 or arguments.queries < 1:
        parser.error("--segments and --queries must both be positive")
    print(json.dumps(run_benchmark(segments=arguments.segments, queries=arguments.queries), indent=2))


if __name__ == "__main__":
    main()
