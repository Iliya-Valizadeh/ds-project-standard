"""The repo's own docs must pass the checks it ships to other repos."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
DOCS = ["README.md", "STANDARD.md", "docs", "tools/README.md"]

COMMANDS = {
    "writing_style_check": ["tools/writing_style_check.py", *DOCS],
    "claims_check": ["tools/claims_check.py", *DOCS],
    "readability_check": ["tools/readability_check.py", *DOCS],
    "links_check": ["tools/links_check.py", *DOCS],
    "readme_sections": ["tools/readme_sections.py", "check", "README.md"],
    "repo_map": ["tools/readme_sections.py", "repo-map", "README.md", "--check"],
}


@pytest.mark.parametrize("name", sorted(COMMANDS))
def test_own_docs_pass_check(name: str) -> None:
    result = subprocess.run(
        [sys.executable, *COMMANDS[name]],
        cwd=REPO,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_whats_weak_exists_and_is_linked() -> None:
    assert (REPO / "docs" / "whats_weak.md").is_file()
    assert "docs/whats_weak.md" in (REPO / "README.md").read_text(encoding="utf-8")
