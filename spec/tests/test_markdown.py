"""Conformance suite for the Markdown form (see ``spec/markdown.md``).

``read_component`` is a small reader written from the rules, enough to check
the fixtures. Other implementations should run the same fixtures.
"""

from __future__ import annotations

import json
from pathlib import Path

import jsonschema
import pytest
import yaml

SPEC_DIR = Path(__file__).resolve().parent.parent
SCHEMA = json.loads((SPEC_DIR / "component.schema.json").read_text(encoding="utf-8"))
FIXTURES = sorted((SPEC_DIR / "tests" / "markdown").glob("*.json"))


def read_component(text: str) -> dict:
    """Return the component in ``text``, or raise ``ValueError``."""
    lines = text.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("no header")
    end = lines.index("---", 1)
    header = yaml.safe_load("\n".join(lines[1:end]))
    if not isinstance(header, dict):
        raise ValueError("bad header")
    component = {key: header[key] for key in SCHEMA["properties"] if key in header}
    body = lines[end + 1 :]
    while body and not body[0].strip():
        body.pop(0)
    while body and not body[-1].strip():
        body.pop()
    component["statement"] = "\n".join(body)
    try:
        jsonschema.Draft202012Validator(SCHEMA).validate(component)
    except jsonschema.ValidationError as exc:
        raise ValueError(exc.message) from exc
    return component


@pytest.mark.parametrize("path", FIXTURES, ids=lambda p: p.stem)
def test_markdown_fixture(path: Path) -> None:
    fixture = json.loads(path.read_text(encoding="utf-8"))
    if fixture["valid"]:
        assert read_component(fixture["markdown"]) == fixture["component"]
    else:
        with pytest.raises(ValueError):
            read_component(fixture["markdown"])


def test_the_two_examples_in_the_spec_are_the_same_component() -> None:
    spec = (SPEC_DIR / "markdown.md").read_text(encoding="utf-8")
    markdown = spec.split("```markdown\n")[1].split("```")[0]
    as_json = spec.split("```json\n")[1].split("```")[0]
    assert read_component(markdown) == json.loads(as_json)
