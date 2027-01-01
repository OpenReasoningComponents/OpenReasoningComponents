# Examples

`components.json` holds components generated from the Iris dataset.

```bash
pip install scikit-learn scipy anthropic

python examples/generate.py -o examples/components.json   # generate them
python examples/prompt.py examples/components.json        # build a prompt
```

## Benchmark

`eval.py` asks a model questions about a made-up customer table. It compares
answers given no context, a data profile (schema, summary statistics and eight
sample rows) and ORC components.

![Average score and input tokens for each condition, at 500 and 5,000 rows](eval_results.png)

| Average score out of 5 | 500 rows | 5,000 rows |
|---|---|---|
| No context | 1.92 | 1.92 |
| Data profile | 3.42 | 3.50 |
| Components | 5.00 | 4.92 |

Components used about 200 input tokens, and the profile about 500.

This is a small test: four questions, three tries each, with Claude Sonnet 5
answering and Claude Opus 5 scoring. The components already state facts close
to what the questions ask, so it shows that models use them well. It doesn't
show that components beat letting a model query the data.
[Exact numbers](eval_results.json).

```bash
export ANTHROPIC_API_KEY=...
pip install matplotlib
python examples/eval.py --sizes 500 5000 --trials 3 --judge \
    --judge-model <a different model> \
    --chart examples/eval_results.png --results-json examples/eval_results.json
```

Add `--dry-run` to see the prompt sizes without an API key.
