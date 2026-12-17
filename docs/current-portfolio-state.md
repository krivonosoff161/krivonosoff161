# Releases and checks

[Profile](../README.md) · [Installation](component-roadmap.md) · [How to read the evidence](security-portfolio.md)

Checked 2026-12-17. The source for the public roadmap is Harness `79ae4e4`.
The release tags below identify the source used to build the packages.

## Agentic Security Harness

Harness 1.14.2 is published on [PyPI](https://pypi.org/project/agentic-security-harness/1.14.2/).
The [release record](https://github.com/krivonosoff161/agentic-security-harness/blob/79ae4e4395a016b4a7afc4693e1742ea33a53751/docs/releases/v1.14.2.md) ties the distribution to
`add81efaad40bf4ff9643a415058b6d912ed36ea`.

The [original publication workflow](https://github.com/krivonosoff161/agentic-security-harness/actions/runs/39063481449) failed overall:
Windows could not find the package on the index before execution. The upload had succeeded.
A [separate read-only run](https://github.com/krivonosoff161/agentic-security-harness/actions/runs/39063673573) passed all seven jobs
on the same artifacts, including Windows and Linux. It did not rebuild the package.

## Agentic Action Authority

[Version 0.4.0](https://pypi.org/project/agentic-action-authority/0.4.0/) adds an optional
[Agent Framework adapter](https://github.com/krivonosoff161/agentic-action-authority/blob/89a031422520a7539d367fbbe9fbf3fde0a36a7b/docs/releases/v0.4.0.md).
The [publication checks](https://github.com/krivonosoff161/agentic-action-authority/actions/runs/40201452651) refer to
`89a031422520a7539d367fbbe9fbf3fde0a36a7b`.
The core works without Harness. The optional writer uses Harness 1.14.2
to create a new UTF-8 file. A different path or different bytes require a new decision.

## Limits

Installing either package or the optional adapter does not approve an action.
Neither product establishes generic containment or the truth of external content.
A passing demo describes the supplied scenarios. Independent review and deployment
decisions are separate. See the [machine-readable record](portfolio-governance.yaml).
