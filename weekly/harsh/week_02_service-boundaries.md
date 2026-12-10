"""
Week 02 (17-08-2026 - 23-08-2026)
Task: Define service boundaries: capture, ASR, summarization, storage, frontend

Why this matters:
The architecture needs clear ownership and payload contracts before implementation can proceed in parallel. These contracts feed the event/API alignment and fixture work.

What this script does:
Records service ownership, versioned event envelopes, and six component hand-offs.
"""

# Week 02 — define service boundaries: capture, asr, summarization, storage, frontend

Defined the knowledge-graph boundary as conservative linking of persisted extracted records with evidence; all components share a versioned event envelope.

## Source artifact

Detailed design and decisions: [docs/service-boundaries.md](../../docs/service-boundaries.md).
