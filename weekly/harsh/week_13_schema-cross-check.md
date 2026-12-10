"""
Week 13 (27-10-2026 - 02-11-2026)
Task: Cross-check schema against Garvit's summarization output

Why this matters:
The schema is useful only if the upstream producer can supply its required fields. This review records an adapter mapping and questions before the contract is finalized.

What this script does:
Records producer-to-schema field mapping and validation expectations.
"""

# Week 13 — cross-check schema against garvit's summarization output

Mapped producer text, type, owner, due date, confidence, and evidence into graph fields; unresolved names and relative dates remain explicit.

## Source artifact

Compatibility review: [docs/schema-cross-check.md](../../docs/schema-cross-check.md).
