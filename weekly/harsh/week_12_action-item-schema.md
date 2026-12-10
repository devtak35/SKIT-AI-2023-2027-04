"""
Week 12 (20-10-2026 - 26-10-2026)
Task: Define action-item schema: owner, due date, status

Why this matters:
Action items need explicit ownership and date uncertainty so RAG does not turn a mention into an assignment. This contract is cross-checked against Garvit’s producer output in Week 13.

What this script does:
Defines action item fields and validation rules aligned with the current graph persistence model.
"""

# Week 12 — define action-item schema: owner, due date, status

Action items carry description, optional resolved person ID, owner status (assigned/unassigned/uncertain), original due-date text, optional normalized due time, lifecycle status, confidence, producer version, and exact evidence. Raw owner text is retained when identity is unresolved.

## Source artifact

Implementation schema: [backend/app/schema.sql](../../backend/app/schema.sql); graph validation: [backend/app/graph_repository.py](../../backend/app/graph_repository.py).
