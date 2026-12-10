"""
Week 04 (31-08-2026 - 06-09-2026)
Task: Align with team on what APIs each service exposes

Why this matters:
The pipeline needs stable event shapes and error rules before each owner implements an adapter. These API agreements constrain the final architecture sign-off.

What this script does:
Records internal events, public endpoints, validation errors, and compatibility rules.
"""

# Week 04 — align with team on what apis each service exposes

Proposed a versioned API/event contract; graph links carry source/target IDs, type, evidence IDs, and confidence.

## Source artifact

Detailed API proposal: [docs/api-alignment.md](../../docs/api-alignment.md).
