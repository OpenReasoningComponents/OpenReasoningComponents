<p align="center">
  <img src="orc_logo.png" alt="OpenReasoningComponents" width="400">
</p>

**OpenReasoningComponents (ORC) is an open format for facts that AI agents can reason with.** Each fact is one plain sentence, with where it came from and what backs it up.

## One fact, three tools

[ELBI](https://github.com/Intelligible/elbi) computed this from a sample customer table. [agent-cabinet](https://github.com/Intelligible/agent-cabinet) saved it as a file (shortened here):

```markdown
---
id: elbi-examples/churn_discount_threshold
type: threshold_rule
scope:
  source: customer_churn
evidence:
  odds_ratio: 8.77
  sample_size: 500
provenance:
  derivation: churn_components
---

Customers receiving discounts above 20% churn substantially more often (32% vs. 5%).
```

Then we asked GPT, in Codex, for a two-sentence answer to "Should we offer a customer a 25% discount to keep them?"

> I wouldn't offer a 25% discount based on our current data. Customers receiving discounts above 20% had a 32% churn rate versus 5% for those receiving smaller discounts, though this correlation doesn't establish causation.

The three tools share no code for this. They only agree on the format.

## The format

Four fields are required:

| Field | What it holds |
|---|---|
| `id` | A unique name, `<namespace>/<name>` |
| `type` | The kind of fact, such as `metric` or `domain_knowledge` |
| `scope` | The source it is about |
| `statement` | The fact, in a sentence a model can read |

`evidence`, `provenance` and links to other facts are optional. A fact can be [JSON](spec/component.md) or [Markdown](spec/markdown.md).

ORC describes a fact. It can't tell you whether the fact is true, so check what produced it.

## Use it

- [Specification](spec/component.md) and [JSON Schema](spec/component.schema.json)
- [Test files](spec/tests/) for checking your own reader or writer
- [Examples and a small benchmark](examples/README.md)

Questions and proposals are welcome as issues. [Apache-2.0](LICENSE).
