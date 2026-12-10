"""
Week 08 (28-09-2026 - 04-10-2026)
Task: Adjust data model to handle diarization edge cases

Why this matters:
The model must preserve identity uncertainty and provenance as transcript quality improves. Later architecture updates and schema contracts build on these rules.

What this script does:
Records revision-aware evidence, session-scoped speaker attribution, and overlap handling.
"""

# Week 08 — adjust data model to handle diarization edge cases

Added immutable segment revisions, exact evidence references, and separate speaker-attribution records so diarization corrections do not rewrite transcript history.

## Source artifact

Data model: [docs/diarization-edge-case-model.md](../../docs/diarization-edge-case-model.md).
