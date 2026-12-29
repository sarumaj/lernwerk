# Contributing

Lernwerk is a small project maintained in spare time. Issues (a wrong answer key, a confusing
explanation, a bug, a broken link) are welcome; so are small pull requests. For anything larger,
open an issue first and ask whether it fits.

- **Content:** the rules are in `AGENTS.md` ("Content formats", "Rules for writing content"). Never
  copy questions or texts from past papers, sample tests or books; write your own and link the
  source. Figures must be your own or under a free licence (public domain, CC0, CC BY, CC BY-SA)
  with author and source.
- **Checks:** run `make content` and `make test`, and `make e2e` when the app changes; the
  Markdown passes `markdownlint-cli2` and `cspell`.
- **Commits:** Conventional Commits (`fix(content): …`, `feat(app): …`).
- **Licence:** contributions are accepted under the project's licence, AGPL-3.0-or-later.

Please do not put personal data (names, progress, screenshots of real accounts) into issues,
commits or pull requests.
