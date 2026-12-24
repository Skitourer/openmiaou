# Contributing

- Read [AGENTS.md](AGENTS.md): conventions apply to people and coding agents alike.
- One pull request per topic, with a [Conventional Commits](https://www.conventionalcommits.org)
  title. State why, what was verified, and what a human must test.
- Any change to the battery, charger or power boards must say how it affects the
  [design review](docs/design-review.md).
- Never commit secrets, personal data, home network details or absolute local paths. Install
  the hooks once with `uvx pre-commit install`.
