# How data moves

[Profile](../README.md) · [Components](portfolio.md) · [Pinned dependencies](component-roadmap.md)

These are separate paths. You do not need every package to try one.

- **Benchmark:** a synthetic scenario goes to two local agents. Harness records each trace and produces a comparison report. [Walkthrough](case-studies/agentic-security-harness.md)
- **Handoff:** AI Agent Handoff prepares the handoff. Transfer Verifier checks provenance and freshness. A valid transfer is not permission to act. [Example](case-studies/agentic-transfer-verification.md)
- **Approval:** a host specifies the bytes and destination. Action Authority checks a signed decision. Only the optional adapter uses the Harness writer. [Scope](https://github.com/krivonosoff161/agentic-action-authority/blob/89a031422520a7539d367fbbe9fbf3fde0a36a7b/docs/releases/v0.4.0.md)
- **Routing:** the filter and router handle request selection and cost. Neither supplies a safety verdict.

## Source

The [roadmap](https://github.com/krivonosoff161/agentic-security-harness/blob/79ae4e4395a016b4a7afc4693e1742ea33a53751/ecosystem/roadmap.yaml) is from Harness `79ae4e4`.
See [governance](portfolio-governance.md) for what a source revision verifies.
