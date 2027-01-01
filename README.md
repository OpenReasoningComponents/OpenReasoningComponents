<p align="center">
  <img src="orc_logo.png" alt="OpenReasoningComponents" width="400">
</p>

**OpenReasoningComponents (ORC) is an open format for giving AI models facts they can reason with.**

A model often gets a fact as a bare sentence: "Big discounts lead to churn." Nobody can tell where it came from or what supports it. ORC keeps the sentence together with its source and evidence, in one small record called a **component**.

## A component

```json
{
  "id": "acme/churn_discount_threshold",
  "type": "threshold_rule",
  "scope": { "source": "customer_churn" },
  "statement": "Customers receiving discounts above 20% churn more often (32% vs. 5%).",
  "evidence": { "odds_ratio": 8.77, "sample_size": 500 }
}
```

The model reads the `statement`. The other fields let people and programs find the component, check it and keep it up to date.

| Field | | What it holds |
|---|---|---|
| `id` | required | A unique name, `<namespace>/<name>` |
| `type` | required | The kind of fact, such as `metric`, `segment` or `domain_knowledge` |
| `scope` | required | The source it describes: a dataset, a document, a person |
| `statement` | required | The fact in plain language |
| `evidence` | optional | The numbers or observations behind it |
| `provenance` | optional | Who or what produced it, and how |
| `relations` | optional | Links to other components |

The [specification](spec/component.md) covers every field. A component can also be a [Markdown file](spec/markdown.md), which is easier to edit by hand.

ORC doesn't check whether a statement is true. That is up to whoever produces it.

## Use it

Save the component above as `component.json` in a copy of this repository, then check it against the [schema](spec/component.schema.json) and put its statement in a prompt:

```python
import json
from pathlib import Path

from jsonschema import validate  # pip install jsonschema

schema = json.loads(Path("spec/component.schema.json").read_text())
component = json.loads(Path("component.json").read_text())
validate(component, schema)

prompt = f"""Known facts:
- {component["statement"]}

Should we offer a customer a 25% discount to keep them?"""
```

There are more [examples and a small benchmark](examples/README.md), and [test files](spec/tests/) for checking your own implementation in any language.

## Tools that use ORC

- [ELBI](https://github.com/Intelligible/elbi) computes components from your data.
- [agent-cabinet](https://github.com/Intelligible/agent-cabinet) stores them as files your agents can search.

To suggest a change or add your tool, [open an issue](https://github.com/OpenReasoningComponents/OpenReasoningComponents/issues). Licensed under [Apache-2.0](LICENSE).
