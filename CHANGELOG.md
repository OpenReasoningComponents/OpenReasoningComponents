# Changelog

## v0.1.0

The first release.

- The component format: [`spec/component.md`](spec/component.md) and its JSON
  Schema, [`spec/component.schema.json`](spec/component.schema.json).
- An optional Markdown form, [`spec/markdown.md`](spec/markdown.md): a
  component's fields in a YAML header and its statement as the body.
- Optional provenance fields for checking freshness: `derivation` and
  `derivation_version`.
- Conformance fixtures for both forms in [`spec/tests/`](spec/tests/).
- Examples that generate components, build a prompt from them, and compare them
  with a data profile and with no context.

The schema has not changed since the repository was first published.
