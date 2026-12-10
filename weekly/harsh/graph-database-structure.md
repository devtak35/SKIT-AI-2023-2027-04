"""
Week 15 (14-11-2026 - 20-11-2026)
Task: Set up the graph database structure

Why this matters:
The finalized graph contract needs a durable implementation while remaining simple to run in fixtures. This foundation enables entity linking and query-time graph expansion.

What this script does:
Records the graph persistence setup, transaction boundary, and evidence checks.
"""

# Week 15 — set up the graph database structure

Set up a relational graph adapter with entity, action-item, relationship, and evidence tables. Graph ingestion validates references to transcript revisions and commits each producer batch atomically.

## Source artifact

Persistence implementation: [backend/app/graph_repository.py](../../backend/app/graph_repository.py); schema: [backend/app/schema.sql](../../backend/app/schema.sql).
