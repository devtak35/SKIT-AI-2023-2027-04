"""
Week 18 (07-12-2026 - 10-12-2026)
Task: Refine graph relationships from test results

Why this matters:
Cross-session graph edges can broaden retrieval, so their identity and evidence
rules must remain conservative after the linking tests. The refinements carry
the tested Week 16–17 behavior into the final graph contract for RAG.

What this script does:
This design note records the relationship refinements supported by the existing
cross-session fixture tests and implementation review through 10 December.
"""

# Week 18 — graph relationship refinement (through 10 December)

## Findings from the linking checks

- Cross-session identity is shared only when the producer supplies the same
  canonical `entity_id`; matching display names, aliases, or diarization labels
  do not merge records.
- An explicit cross-session entity keeps each session's evidence references
  separate. A query scoped to one session cites evidence from that session.
- Aliases are descriptive and deduplicated case-insensitively. They do not
  participate in identity resolution.
- Relationship endpoints must already exist and be distinct. Unsupported
  relationship types and confidence values outside 0–1 are rejected.

## Refinements carried forward

1. Keep the canonical entity ID as the only cross-session linking key. A
   future user-confirmed merge can supply that key; fuzzy name matching remains
   a review suggestion, not an automatic graph write.
2. Keep transcript evidence scoped by session, segment, and revision. Graph
   expansion may discover related records, but answer citations must resolve
   to the exact session-local evidence used.
3. Preserve observed aliases for display and search, while keeping them out of
   identity decisions.
4. Keep relationship endpoint and confidence validation at ingestion so bad
   edges cannot enter retrieval.

## Output and next hand-off

The current graph repository and Week 17 fixtures implement these rules. The
next graph work should add relationship-specific evidence validation and
idempotency only after the producer contract confirms how edge evidence is
represented; the current relationship table stores edge evidence as JSON and
has no dedicated session-scoped edge provenance table.

## Source artifacts

- [Entity linking implementation](entity-linking-across-meetings.py)
- [Sample linking checks](test-entity-linking.py)
- [Graph repository](../../backend/app/graph_repository.py)
- [Graph acceptance tests](../../backend/tests/test_graph_rag.py)
