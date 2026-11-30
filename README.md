# antoniot0rres.github.io

Personal site of António Torres: a full-screen photograph with a depth-parallax effect, a name and a small menu. A single `index.html` with no build step.

## Test locally

From the repository root:

```
py -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` straight from disk does not work.

## Publish

GitHub Pages publishes the root of `main`, so anything pushed there goes live. Work on a branch and merge it through a pull request.
