# antoniot0rres.github.io

Personal site of António Torres: a full-screen photograph with a depth-parallax effect, a name and a small menu. A single `index.html` with no build step.

## Test locally

From the repository root:

```
py -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` straight from disk does not work.

## Update the links

The links are edited on Linktree. `links.json` is a copy of them, refreshed only on request:

1. On GitHub, open Actions, choose "Update links from Linktree" and press "Run workflow".
2. The run checks all links, commits the new `links.json` to `main` and publishes the site, which takes a few minutes. If a link fails the check, the run fails and the site keeps the old links.

The same copy can be made locally with `py .github/update_links.py`.

## Publish

GitHub Pages publishes the root of `main`, so anything pushed there goes live. Work on a branch and merge it through a pull request; only the links workflow commits to `main` directly.
