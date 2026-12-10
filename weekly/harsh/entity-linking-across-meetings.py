"""
Week 16 (21-11-2026 - 29-11-2026)
Task: Build entity-linking logic across meetings

Why this matters:
Cross-meeting retrieval needs one canonical entity to collect evidence from
separate sessions. Reusing that identity must remain explicit and auditable;
the next week's sample checks protect against accidental name-based merges.

What this script does:
Runs the focused acceptance case for explicit cross-session entity linking,
including alias accumulation and session-specific evidence citations.
"""

from __future__ import annotations

import subprocess
import sys


def main() -> int:
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "backend/tests/test_graph_rag.py::test_explicit_entity_id_links_evidence_across_sessions_without_merging_citations",
        ],
        check=False,
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
