from __future__ import annotations

import json
import unittest
from pathlib import Path

from tools.validate_security_portfolio_projection import (
    PUBLIC_FILES,
    validate_component,
    validate_inventory,
)


ROOT = Path(__file__).resolve().parents[1]


class EcosystemProfileTests(unittest.TestCase):
    def test_profile_manifest_is_projection_only(self) -> None:
        component = json.loads((ROOT / "component.yaml").read_text(encoding="utf-8"))

        self.assertEqual(
            component["schema_version"], "AgenticSecurityEcosystemComponent.v1"
        )
        self.assertEqual(component["component_id"], "krivonosoff161")
        self.assertEqual(component["kind"], "profile_projection")
        self.assertEqual(component["integration_status"], "standalone")
        self.assertEqual(component["authority"], "none")
        self.assertEqual(
            component["package"],
            {
                "name": None,
                "version": None,
                "install": None,
                "entry_points": [],
            },
        )

    def test_current_security_docs_use_harness_public_authority(self) -> None:
        current = (
            (ROOT / "README.md").read_text(encoding="utf-8")
            + (ROOT / "docs" / "component-roadmap.md").read_text(encoding="utf-8")
            + (ROOT / "docs" / "security-portfolio.md").read_text(encoding="utf-8")
        )

        self.assertIn(
            "agentic-security-harness/blob/main/ecosystem/roadmap.yaml", current
        )
        self.assertIn("Authority: `none`", current)

    def test_security_projection_is_pinned_to_merged_harness_main(self) -> None:
        governance = json.loads(
            (ROOT / "docs" / "portfolio-governance.yaml").read_text(encoding="utf-8")
        )
        security = governance["source_pins"]["security"]

        self.assertEqual(
            security["harness_baseline"],
            "79ae4e4395a016b4a7afc4693e1742ea33a53751",
        )
        self.assertEqual(
            security["canonical_roadmap_sha256"],
            "db1226a1925dcd05a53e6b0c9a6fe5fb7cd50115f9ab15fef69d3ad939bab62e",
        )

        for relative_path in (
            "docs/current-portfolio-state.md",
            "docs/execution-map.md",
        ):
            text = (ROOT / relative_path).read_text(encoding="utf-8")
            self.assertIn("Harness `79ae4e4`", text)

    def test_current_releases_preserve_activation_boundaries(self) -> None:
        current = (ROOT / "docs" / "current-portfolio-state.md").read_text(
            encoding="utf-8"
        )
        roadmap = (ROOT / "docs" / "component-roadmap.md").read_text(
            encoding="utf-8"
        )
        catalog = (ROOT / "docs" / "portfolio.md").read_text(encoding="utf-8")
        normalized_current = " ".join(current.split())

        self.assertIn("`agentic-llm-router`", roadmap)
        self.assertIn("Harness 1.14.2 is published", normalized_current)
        self.assertIn("agentic-action-authority/0.4.0/", normalized_current)
        self.assertIn("Installing either package or the optional adapter does not approve an action", normalized_current)
        self.assertIn("Neither product establishes generic containment or the truth of external content", normalized_current)
        self.assertIn("resolves exact companion versions from public PyPI", roadmap)
        self.assertIn("Installation does not activate an extension", roadmap)
        for coordinate in (
            "agentic-transfer-verifier==0.2.1",
            "agentic-transfer-verifier-harness-extension==1.0.1",
            "ai-agent-handoff==0.3.0",
            "ai-agent-handoff-harness-extension==1.0.0",
            "llm-safety-playbooks==0.1.0",
            "agentic-llm-router==0.2.1",
            "llm-cheap-filter==0.2.0",
        ):
            self.assertIn(coordinate, roadmap)
        self.assertIn(
            "[llm-router](https://github.com/krivonosoff161/llm-router) | `contract_only`",
            catalog,
        )

    def test_unlisted_file_is_rejected(self) -> None:
        for path in ("notes.md", "docs/archive.yaml", "tools/local.py", ".hidden"):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "inventory"):
                validate_inventory(set(PUBLIC_FILES) | {path})

    def test_missing_banner_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "inventory"):
            validate_inventory(set(PUBLIC_FILES) - {"docs/assets/agent-security.svg"})

    def test_unlisted_document_is_rejected(self) -> None:
        component = json.loads((ROOT / "component.yaml").read_text(encoding="utf-8"))
        component["docs"].append({"path": "notes.md", "role": "historical"})
        with self.assertRaisesRegex(ValueError, "documentation drift"):
            validate_component(component)
