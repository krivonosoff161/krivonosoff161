"""Check the tracked public surface and its component documentation."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_FILES = frozenset({
    ".gitattributes",
    ".github/workflows/roadmap.yml",
    ".gitignore",
    "LICENSE",
    "README.md",
    "component.yaml",
    "docs/assets/agent-security.svg",
    "docs/case-studies/agentic-security-harness.md",
    "docs/case-studies/agentic-transfer-verification.md",
    "docs/component-roadmap.md",
    "docs/current-portfolio-state.md",
    "docs/documentation-contract.md",
    "docs/execution-map.md",
    "docs/portfolio-governance.md",
    "docs/portfolio-governance.yaml",
    "docs/portfolio.md",
    "docs/security-portfolio.md",
    "tests/test_ecosystem_profile.py",
    "tests/test_portfolio_governance.py",
    "tools/validate_portfolio_governance.py",
    "tools/validate_security_portfolio_projection.py",
})
COMPONENT_DOCS = [
    {"path": "README.md", "role": "component-front-door"},
    {"path": "docs/component-roadmap.md", "role": "component-owned"},
    {"path": "docs/portfolio.md", "role": "component-owned"},
    {"path": "docs/current-portfolio-state.md", "role": "current-snapshot"},
]


def validate_inventory(paths: set[str]) -> None:
    if paths != PUBLIC_FILES:
        raise ValueError("unexpected public file inventory; review the staged paths")


def validate_component(component: dict) -> None:
    if component.get("docs") != COMPONENT_DOCS:
        raise ValueError("component documentation drift")
    if component.get("evidence_refs") != [
        "docs/component-roadmap.md", "docs/portfolio-governance.yaml"
    ]:
        raise ValueError("component evidence drift")
    if component.get("authority") != "none" or component.get("visibility") != "public":
        raise ValueError("component must be public and advisory only")


def main() -> int:
    index = subprocess.check_output(["git", "ls-files", "-z", "--stage"], cwd=ROOT)
    paths = set()
    for entry in index.split(b"\0"):
        if not entry:
            continue
        metadata, raw_path = entry.split(b"\t", 1)
        mode, _, stage = metadata.split()
        if mode not in {b"100644", b"100755"} or stage != b"0":
            raise ValueError("unexpected tracked file type or unresolved entry")
        paths.add(raw_path.decode("utf-8"))
    validate_inventory(paths)
    if any((ROOT / path).is_symlink() or not (ROOT / path).is_file() for path in paths):
        raise ValueError("missing or redirected file in public tree")
    validate_component(json.loads((ROOT / "component.yaml").read_text(encoding="utf-8")))
    print(f"Verified {len(paths)} tracked files and public component references.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
