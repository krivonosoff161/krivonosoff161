# Documentation guide

Start with the [profile](../README.md) or go straight to the [package table](component-roadmap.md).

| Question | Answer |
| --- | --- |
| What can I install? | [Exact package coordinates](component-roadmap.md) and [release checks](current-portfolio-state.md) |
| Which project owns this feature? | [Public repositories](portfolio.md) and [data flow](execution-map.md) |
| What does a test show? | [Review guide](security-portfolio.md) and [worked examples](execution-map.md) |
| Where do the facts come from? | [Governance](portfolio-governance.md), [machine record](portfolio-governance.yaml) and [component manifest](../component.yaml) |
| How are changes checked? | [AI-assisted workflow](ai-assisted-workflow.md) |

## Updating a claim

1. Check the owning project's merged documentation and, for published packages, the exact release and index record.
2. Update the machine record first. Keep the release tag, merged commit and content digest separate.
3. Update affected examples, links and tests. Preserve failures and label historical evidence.
4. Run both validators and the test suite from the repository root:

```console
python tools/validate_security_portfolio_projection.py
python tools/validate_portfolio_governance.py
python -m unittest discover -s tests
```

Local checks are not a live check of external services. Before publishing, verify
public destinations without credentials. Do not link readers to private repositories.
Historical projections, old case studies and workflow notes cannot override a current release
or authorize an operation. Never publish secrets, private evidence or raw model output.
