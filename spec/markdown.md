# Markdown form

A component can also be stored as a Markdown file that people can read and edit:

```markdown
---
id: intelligible/churn_discount_threshold
type: threshold_rule
scope:
  source: customer_churn
evidence:
  odds_ratio: 1.7
  sample_size: 4821
provenance:
  derivation: churn_discount_threshold
  derivation_version: a3f8c9e21d40b7f6
---

Customers receiving discounts above 20% churn substantially more often.
```

This is the same component as:

```json
{
  "id": "intelligible/churn_discount_threshold",
  "type": "threshold_rule",
  "scope": { "source": "customer_churn" },
  "statement": "Customers receiving discounts above 20% churn substantially more often.",
  "evidence": { "odds_ratio": 1.7, "sample_size": 4821 },
  "provenance": {
    "derivation": "churn_discount_threshold",
    "derivation_version": "a3f8c9e21d40b7f6"
  }
}
```

## Rules

1. The component's fields go in a YAML header between two `---` lines, with the same names and values as in JSON.
2. Everything after the header is the `statement`.
3. Other header fields are allowed. They are not part of the component, and a reader may ignore them.

The result must validate against the schema. The fixtures in [`tests/markdown/`](./tests/markdown/) cover the edge cases.
