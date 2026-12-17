# Install the companion packages

[Profile](../README.md) · [Release checks](current-portfolio-state.md) · [Repository directory](portfolio.md)

Start with [Harness 1.14.2](https://github.com/krivonosoff161/agentic-security-harness/blob/79ae4e4395a016b4a7afc4693e1742ea33a53751/README.md#quickstart) on Python 3.11.
Choose only the extras your application needs. For example, to check a handoff:

```console
python -m pip install "agentic-security-harness[handoff,transfer]==1.14.2"
python -m pip check
```

| Extra | Packages selected by Harness 1.14.2 |
| --- | --- |
| `transfer` | [`agentic-transfer-verifier==0.2.1`](https://pypi.org/project/agentic-transfer-verifier/0.2.1/) and [`agentic-transfer-verifier-harness-extension==1.0.1`](https://pypi.org/project/agentic-transfer-verifier-harness-extension/1.0.1/) |
| `handoff` | [`ai-agent-handoff==0.3.0`](https://pypi.org/project/ai-agent-handoff/0.3.0/) and [`ai-agent-handoff-harness-extension==1.0.0`](https://pypi.org/project/ai-agent-handoff-harness-extension/1.0.0/) |
| `playbooks` | [`llm-safety-playbooks==0.1.0`](https://pypi.org/project/llm-safety-playbooks/0.1.0/) |
| `router` | [`agentic-llm-router==0.2.1`](https://pypi.org/project/agentic-llm-router/0.2.1/) |
| `filter` | [`llm-cheap-filter==0.2.0`](https://pypi.org/project/llm-cheap-filter/0.2.0/) |

The `all` extra resolves exact companion versions from public PyPI for the five
rows above. It excludes Action Authority and the separate document-agent extra.
The router repository is called `llm-router`; its distribution is `agentic-llm-router`.

Installation does not activate an extension. Review its metadata and choose
whether to bind it in the host. See the [extension guide](https://github.com/krivonosoff161/agentic-security-harness/blob/79ae4e4395a016b4a7afc4693e1742ea33a53751/docs/companion-extensions.md)
and [component compatibility](https://github.com/krivonosoff161/agentic-security-harness/blob/79ae4e4395a016b4a7afc4693e1742ea33a53751/docs/ecosystem-components.md).

## Approve a file

For the approval core alone use `agentic-action-authority==0.4.0`.
The dependency runs in the other direction for the file adapter:

```console
python -m pip install "agentic-action-authority[harness]==0.4.0"
python -m pip check
```

That extra installs Harness 1.14.2. The [Agent Framework extra](https://github.com/krivonosoff161/agentic-action-authority/blob/89a031422520a7539d367fbbe9fbf3fde0a36a7b/docs/releases/v0.4.0.md)
also selects the framework SDK. Neither signs an approval.

## Sources

The [Harness roadmap](https://github.com/krivonosoff161/agentic-security-harness/blob/main/ecosystem/roadmap.yaml)
owns project sequencing. The [release metadata](https://github.com/krivonosoff161/agentic-security-harness/blob/v1.14.2/pyproject.toml)
pins the packages above. For planned work, see the [current roadmap](https://github.com/krivonosoff161/agentic-security-harness/blob/main/docs/ecosystem-roadmap.md).

Authority: `none`
