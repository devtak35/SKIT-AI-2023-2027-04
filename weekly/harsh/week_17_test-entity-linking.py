"""
Week 17 (30-11-2026 - 06-12-2026)
Task: Test linking logic on sample data

Why this matters:
Entity links feed cross-session graph retrieval, so sample checks must show
both that an explicit canonical ID shares identity and that names or speaker
labels alone never merge people from separate meetings.

What this script does:
Runs the sample-data acceptance cases for explicit links and conservative
non-linking across two transcript sessions.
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
            "backend/tests/test_graph_rag.py::test_names_and_speaker_labels_do_not_auto_link_entities",
        ],
        check=False,
    ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
