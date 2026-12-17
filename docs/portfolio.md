# Project directory

[Profile](../README.md) · [Package versions](component-roadmap.md) · [Release checks](current-portfolio-state.md)

| Repository | Integration | What to use it for |
| --- | --- | --- |
| [agentic-security-harness](https://github.com/krivonosoff161/agentic-security-harness) | `suite_verified` | Run local scenarios and inspect the traces. |
| [agentic-action-authority](https://github.com/krivonosoff161/agentic-action-authority) | `standalone` | Bind an approval to one action. Its optional file adapter calls Harness. |
| [agentic-transfer-verifier](https://github.com/krivonosoff161/agentic-transfer-verifier) | `extension_candidate` | Check where a transfer came from and whether it is still valid. |
| [ai-agent-handoff](https://github.com/krivonosoff161/ai-agent-handoff) | `extension_candidate` | Package context for the next agent. |
| [llm-safety-playbooks](https://github.com/krivonosoff161/llm-safety-playbooks) | `standalone` | Give operators examples and checklists. |
| [llm-router](https://github.com/krivonosoff161/llm-router) | `contract_only` | Route requests and account for usage. |
| [llm-cheap-filter](https://github.com/krivonosoff161/llm-cheap-filter) | `standalone` | Triage inputs before sending a request to a more expensive model. |

The [compatibility table](https://github.com/krivonosoff161/agentic-security-harness/blob/79ae4e4395a016b4a7afc4693e1742ea33a53751/docs/ecosystem-components.md) describes how
Harness tests a component. An installable package is not necessarily a runtime extension.
For the source and ownership rules, read [how the documents fit together](documentation-contract.md).
