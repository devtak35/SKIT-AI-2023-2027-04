"""
Week 01 (10-08-2026 - 16-08-2026)
Task: Review existing meeting-tool architectures, sketch the high-level design

Why this matters:
A stable pipeline direction lets each teammate build independently while preserving evidence for cited answers. This review becomes the basis for service boundaries, graph scope, and retrieval design.

What this script does:
Records the selected modular pipeline, storage roles, provenance rules, and architecture tradeoffs.
"""

# Week 01 — review existing meeting-tool architectures, sketch the high-level design

Selected a modular pipeline with asynchronous hand-offs; PostgreSQL is canonical, vector search is derived, and the graph enriches retrieval while transcript evidence remains the citation source.

## Source artifact

Detailed design and decisions: [docs/architecture-review.md](../../docs/architecture-review.md).
