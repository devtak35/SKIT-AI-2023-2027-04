"""
Week 14 (03-11-2026 - 13-11-2026)
Task: Finalize and document the schema

Why this matters:
Producer compatibility review exposed the fields and uncertainty rules needed by the durable model. The finalized schema is the prerequisite for graph persistence.

What this script does:
Summarizes the finalized graph record contract and its concrete SQLite/PostgreSQL tables.
"""

# Week 14 — finalize and document the schema

Finalized graph_entities, graph_action_items, graph_relationships, and graph_evidence around explicit identity, evidence references, confidence, status, and producer metadata. SQLite fixtures and PostgreSQL share the same application-level contract.

## Source artifact

Canonical schema files: [backend/app/schema.sql](../../backend/app/schema.sql) and [backend/app/schema_postgres.sql](../../backend/app/schema_postgres.sql); entity rules: [docs/entity-types.md](../../docs/entity-types.md).
