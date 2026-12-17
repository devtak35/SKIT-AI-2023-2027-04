"""
Week 19 (14-12-2026 - 17-12-2026)
Task: Finalize the knowledge graph structure for RAG

Why this matters:
Cross-session retrieval needs durable entity identity without combining source
evidence from separate meetings. This contract closes the graph design using
the existing persistence, repository, and citation behavior as evidence.

What this document does:
Records the implemented graph record model, identity and evidence rules,
retrieval boundary, and remaining integration limitations as of 17 December.
"""

# Knowledge graph contract for RAG

## Final structure

The graph is a relational, evidence-backed layer shared by SQLite fixtures and
PostgreSQL storage. Its contract has four parts:

- `graph_entities` stores canonical people, topics, and decisions, with
  descriptive aliases, status, confidence, and producer metadata.
- `graph_action_items` stores session-scoped tasks, owner state, due-date
  wording, lifecycle status, and optional links to people and decisions.
- `graph_relationships` stores typed, confidence-scored edges between stored
  entities.
- `graph_evidence` links entities and action items to exact transcript
  segments and revisions within the originating session.

The schema and ingestion boundary are implemented in
[`backend/app/schema.sql`](../../backend/app/schema.sql),
[`backend/app/schema_postgres.sql`](../../backend/app/schema_postgres.sql), and
[`backend/app/graph_repository.py`](../../backend/app/graph_repository.py).
The API exposes producer ingestion and session-scoped graph records through
`POST /v1/graph/records` and `GET /v1/sessions/{session_id}/records`.

## Identity and provenance rules

1. Cross-session entity identity is shared only when a producer supplies the
   same canonical `entity_id`. Display names, aliases, and speaker labels do
   not merge records.
2. Every entity and action item needs evidence resolving to an existing
   `(session_id, segment_id, revision)`. Evidence stays session-scoped even
   when the canonical entity is shared across sessions.
3. Correcting a transcript revision marks derived graph claims for review;
   the old evidence reference remains tied to its immutable revision.
4. Ingestion validates entity types, relationship endpoints and types,
   confidence ranges, action-item owner references, and evidence before
   committing the producer batch.
5. Fuzzy identity matching and unsupported edge provenance are not write-time
   graph behavior. A future identity merge must provide an explicit canonical
   ID; relationship provenance can be expanded when producer evidence shape
   is agreed.

## RAG boundary

The API composes `GroundedRAG` with the transcript and graph repositories.
Query scope is provided as session IDs; graph expansion may add context, but
returned citations resolve to the exact session, segment, and revision used.
When retrieval cannot find supported evidence, the response marks
`insufficient_evidence` instead of manufacturing a citation. This preserves a
small relational graph boundary that can later be replaced behind the same
application contract.

## Acceptance evidence and hand-off

`backend/tests/test_graph_rag.py` covers evidence validation, review status
after transcript correction, explicit cross-session identity with distinct
citations, rejection of name-only identity merging, relationship endpoint
validation, and insufficient-evidence responses. The current graph structure
is sufficient for the RAG contract. Relationship-level session provenance and
fuzzy identity review remain follow-up work because the current producer
contract does not provide enough evidence to implement them safely.
