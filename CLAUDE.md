# CLAUDE.md - antoniotorres.eu

Personal website: one `index.html`, no build, lint or test step.

Layout, deployment, architecture and the reasons behind decisions are in the private `hub` repository, `docs/home/`
(a sibling folder on the owner's machine). Read `decisions.md` there before changing behaviour, and record new decisions
there, never here: this repository is public and holds code only.

## Hard rules

- Every push to `main` publishes. Work on a branch, test locally (`py -m http.server 8000`), open a pull request. Only the
  links workflow commits to `main`, and only `links.json`.
- `links.json` is generated: never edit it by hand.
- Files are published unless listed in `_config.yml`. No secrets or personal data.
- Check the desktop pointer, the touch screen in portrait, `prefers-reduced-motion` and the static fallback when a change
  reaches them.
- The About text is written by the owner: never write it for them.
- Global rules apply by ID. CLOSE-01 is the only closing block.
