from __future__ import annotations

import copy
import unittest

from tools.validate_portfolio_governance import (
    GOVERNANCE,
    GovernanceError,
    load_json,
    validate_all,
    validate_public_target,
    validate_readme_navigation,
    validate_install_guide,
    README,
    ROOT,
    validate_governance,
)


class PortfolioGovernanceTests(unittest.TestCase):
    def test_repository_state_is_valid(self) -> None:
        validate_all()

    def test_rejects_nonpublic_links(self) -> None:
        for path in ("hidden-example", "%68idden-example", "unknown-project"):
            with self.assertRaisesRegex(GovernanceError, "non-public"):
                validate_public_target(f"https://github.com/krivonosoff161/{path}/issues")

    def test_rejects_stale_roadmap_commit(self) -> None:
        value = load_json(GOVERNANCE)
        value["source_pins"]["security"]["harness_baseline"] = "0" * 40
        with self.assertRaisesRegex(GovernanceError, "roadmap revision"):
            validate_governance(value)

    def test_rejects_changed_release_and_example(self) -> None:
        value = load_json(GOVERNANCE)
        source = README.read_text(encoding="utf-8")
        for old in ("/0.4.0/", "==1.14.2"):
            with self.assertRaisesRegex(GovernanceError, "version drift"):
                validate_readme_navigation(value, source.replace(old, "9.9.9"))
        value["product_releases"][1]["version"] = "9.9.9"
        with self.assertRaisesRegex(GovernanceError, "release evidence"):
            validate_governance(value)

    def test_rejects_wrong_module_or_link(self) -> None:
        value = load_json(GOVERNANCE)
        text = (ROOT / "docs/component-roadmap.md").read_text(encoding="utf-8")
        for old in ("agentic-llm-router==0.2.1", "agentic-llm-router/0.2.1/"):
            with self.assertRaisesRegex(GovernanceError, "drift"):
                validate_install_guide(value, text.replace(old, "unknown"))

    def test_duplicate_owner_is_rejected(self) -> None:
        value = copy.deepcopy(load_json(GOVERNANCE))
        value["repository_owners"][1]["role"] = value["repository_owners"][0]["role"]
        with self.assertRaisesRegex(GovernanceError, "unique"):
            validate_governance(value)

    def test_owner_promotion_is_rejected(self) -> None:
        value = copy.deepcopy(load_json(GOVERNANCE))
        value["repository_owners"][0]["id"] = "profile-shadow"
        with self.assertRaisesRegex(GovernanceError, "owner drift"):
            validate_governance(value)

    def test_published_release_requires_evidence(self) -> None:
        value = copy.deepcopy(load_json(GOVERNANCE))
        value["product_releases"][1]["evidence"] = ""
        with self.assertRaisesRegex(GovernanceError, "product release evidence or scope drift"):
            validate_governance(value)

    def test_wrong_publication_receipt_is_rejected(self) -> None:
        value = copy.deepcopy(load_json(GOVERNANCE))
        value["product_releases"][1]["evidence"] = (
            "https://github.com/krivonosoff161/agentic-action-authority/actions/runs/40075663863"
        )
        with self.assertRaisesRegex(GovernanceError, "product release evidence or scope drift"):
            validate_governance(value)

    def test_product_scope_cannot_be_promoted_to_generic_containment(self) -> None:
        value = copy.deepcopy(load_json(GOVERNANCE))
        value["product_releases"][1]["scope"] = "generic_containment"
        with self.assertRaisesRegex(GovernanceError, "product release evidence or scope drift"):
            validate_governance(value)

    def test_semantic_digest_change_is_rejected(self) -> None:
        value = copy.deepcopy(load_json(GOVERNANCE))
        value["source_pins"]["security"]["canonical_roadmap_sha256"] = "0" * 64
        with self.assertRaisesRegex(GovernanceError, "digest pin drift"):
            validate_governance(value)

    def test_extra_source_is_rejected(self) -> None:
        value = load_json(GOVERNANCE)
        value["source_pins"]["unlisted"] = {}
        with self.assertRaisesRegex(GovernanceError, "unexpected source"):
            validate_governance(value)

    def test_extra_owner_is_rejected(self) -> None:
        value = load_json(GOVERNANCE)
        value["repository_owners"].append(
            {"role": "unlisted", "id": "example", "authority": "none"}
        )
        with self.assertRaisesRegex(GovernanceError, "owner drift"):
            validate_governance(value)

    def test_extra_document_is_rejected(self) -> None:
        value = load_json(GOVERNANCE)
        value["document_roles"]["notes"] = "notes.md"
        with self.assertRaisesRegex(GovernanceError, "document roles"):
            validate_governance(value)


if __name__ == "__main__":
    unittest.main()
