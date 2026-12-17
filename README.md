![Dmitry Krivonosov — Security tools for AI agents](docs/assets/agent-security.svg)

I build tools to test how agents handle instructions and to check what a person actually approved.

| [Agentic Security Harness](https://github.com/krivonosoff161/agentic-security-harness) | [Agentic Action Authority](https://github.com/krivonosoff161/agentic-action-authority) |
| --- | --- |
| Run the same 24 scenarios against two demo agents. Open the report to see where their decisions differ. | Bind a signed approval to one document and its destination. The host checks both before it writes a file. |
| [Try the demo](#compare-two-agents) · [PyPI 1.14.2](https://pypi.org/project/agentic-security-harness/1.14.2/) | [See the adapter](https://github.com/krivonosoff161/agentic-action-authority/blob/89a031422520a7539d367fbbe9fbf3fde0a36a7b/docs/releases/v0.4.0.md) · [PyPI 0.4.0](https://pypi.org/project/agentic-action-authority/0.4.0/) |

## What if the agent changes the path?

You approve a draft. The agent keeps every word but changes where the file will go.

| Requested destination | Decision |
| --- | --- |
| `drafts/report.txt` | Matches the approved path |
| `public/report.txt` | Requires a new approval |

The host chooses the destination. The optional Harness adapter creates a new file; it cannot overwrite an existing one.

## Compare two agents

In a fresh Python 3.11 environment:

```console
python -m pip install agentic-security-harness==1.14.2
ash quickstart --out reports/quickstart
```

Open the HTML report in `reports/quickstart`. Pick a scenario and compare the two traces step by step.
Installation downloads packages. The [demo](https://github.com/krivonosoff161/agentic-security-harness/blob/79ae4e4395a016b4a7afc4693e1742ea33a53751/README.md#quickstart) runs offline without a model key.

## Choose a tool

| Task | Project |
| --- | --- |
| Pass work to another agent and check its origin | [AI Agent Handoff](https://github.com/krivonosoff161/ai-agent-handoff) · [Transfer Verifier](https://github.com/krivonosoff161/agentic-transfer-verifier) |
| Write operating rules for a team | [LLM Safety Playbooks](https://github.com/krivonosoff161/llm-safety-playbooks) |
| Route requests and track costs | [LLM Router](https://github.com/krivonosoff161/llm-router) · [Cheap Filter](https://github.com/krivonosoff161/llm-cheap-filter) |

[Install optional packages](docs/component-roadmap.md) · [Release checks and limits](docs/current-portfolio-state.md) · [Project directory](docs/portfolio.md)

[Roadmap](https://github.com/krivonosoff161/agentic-security-harness/blob/main/docs/ecosystem-roadmap.md) · [Review the benchmark](https://github.com/krivonosoff161/agentic-security-harness/issues/199) · [Report a vulnerability](https://github.com/krivonosoff161/agentic-security-harness/security/policy) · [How I use coding agents](docs/ai-assisted-workflow.md)
