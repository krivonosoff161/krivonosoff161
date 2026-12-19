![Dmitry Krivonosov — Auditing AI agent workflows](docs/assets/agent-security.svg)

I build tools to compare what you asked an agent to do, what you approved, and what it actually did.

> **You approved a write to `drafts/report.txt`. A second agent proposes `public/report.txt`. Does your approval still apply?**
>
> Not with Action Authority. Even if the text is identical, the host needs a new approval for the new destination.

## What do you want to check?

### Where did two agents make different decisions?

[Agentic Security Harness](https://github.com/krivonosoff161/agentic-security-harness) runs the same 24 scenarios against two demo agents. [Compare their traces](#compare-two-agents) to find the first step where they diverge.

### What exactly did a person approve?

[Agentic Action Authority](https://github.com/krivonosoff161/agentic-action-authority) binds a signed approval to a document and its destination. The host checks both. The [optional file adapter](https://github.com/krivonosoff161/agentic-action-authority/blob/89a031422520a7539d367fbbe9fbf3fde0a36a7b/docs/releases/v0.4.0.md) can create a file but cannot overwrite one. [PyPI 0.4.0](https://pypi.org/project/agentic-action-authority/0.4.0/)

### What did the next agent inherit?

[AI Agent Handoff](https://github.com/krivonosoff161/ai-agent-handoff) packages context for the next agent. [Transfer Verifier](https://github.com/krivonosoff161/agentic-transfer-verifier) checks where a transfer came from and whether it is still valid. Passing along the task does not, by itself, authorize the next action.

## Compare two agents

Try [Harness 1.14.2](https://pypi.org/project/agentic-security-harness/1.14.2/) in a fresh Python 3.11 environment:

```console
python -m pip install agentic-security-harness==1.14.2
ash quickstart --out reports/quickstart
```

Open the HTML report in `reports/quickstart`. Pick a scenario and compare the two traces step by step.
Installation downloads packages. The [demo](https://github.com/krivonosoff161/agentic-security-harness/blob/79ae4e4395a016b4a7afc4693e1742ea33a53751/README.md#quickstart) runs offline without a model key.

## Related tools

| Task | Project |
| --- | --- |
| Write operating rules for a team | [LLM Safety Playbooks](https://github.com/krivonosoff161/llm-safety-playbooks) |
| Route requests between models and track costs | [LLM Router](https://github.com/krivonosoff161/llm-router) |
| Decide which inputs need a more expensive model | [Cheap Filter](https://github.com/krivonosoff161/llm-cheap-filter) |

[Install optional packages](docs/component-roadmap.md) · [Release checks and limits](docs/current-portfolio-state.md) · [Project directory](docs/portfolio.md)

[Roadmap](https://github.com/krivonosoff161/agentic-security-harness/blob/main/docs/ecosystem-roadmap.md) · [Review the benchmark](https://github.com/krivonosoff161/agentic-security-harness/issues/199) · [Report a vulnerability](https://github.com/krivonosoff161/agentic-security-harness/security/policy)
