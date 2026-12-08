# Changelog

All notable changes to this project are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and each release matches a
git tag.

## [Unreleased]

### Added

- This repo's own docs now pass its checks. `CLAIMS.md`, `docs/whats_weak.md` and
  `tests/test_repo_docs.py` run the writing, claims, readability, link and README checks
  on them.
- The README opens with what the checks enforce and one failing example.

## [1.2] - 2026-10-29

### Changed

- The writing-style check script is now `tools/writing_style_check.py`. The rules and the
  zero-flag threshold are the same. Two flag names changed: "puffery word" and "chatty
  address". Repos that run `copier update` get the new file and Makefile line.
- `STANDARD.md` lists the writing-style rules as my own rules and no longer cites an
  outside page for them.

## [1.1] - 2026-10-29

### Removed

- A per-repo notes file from the standard, the template and the example. New repos no
  longer get it, and `make check-docs` no longer lists it.

### Changed

- The template and the example tell GitHub to leave the Makefile out of the language
  bar (`.gitattributes`).
- The docs, CI step names and the repo map call the prose check the writing-style
  check.

## [1.0] - 2026-09-25

The first release. `copier copy` without `--vcs-ref` now uses this tag.

### Added

- Checks in `tools/`: writing style, claims, readability, local links, README
  sections, and a lychee config for web links, each with tests.
- A Copier template in `template/` with every file the house standard asks for,
  including CI, docs, a decision record folder and an ML Test Score page.
- A worked example on synthetic data: a mean baseline against a linear model, with
  bootstrap intervals and one chart.
- `STANDARD.md`, the house rules on one page (a draft I still have to edit).
- `examples/example-project/`, rendered from the template and checked for drift in CI.
- CI for this repo: tool tests, the example check with a fresh evaluation, the
  example's own gates, and a web link check.
- A README, an MIT license file and this changelog.
