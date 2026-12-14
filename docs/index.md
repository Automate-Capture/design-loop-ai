# DesignLoop AI

DesignLoop AI scores a web page's HTML for contrast, layout balance and accessibility, and runs a loop that edits a design spec by fixed rules until those scores move.

!!! note "Status"
    An experimental implementation, run from a source checkout. The scoring functions in `metrics.py` run on their own. The loop needs a `sources/0c16ae7e/` folder that is not in the repository (see [Installation](getting-started/installation.md)). It does not learn, it uses no screenshots and no image or language model; it reads the HTML text. The repository records one 10-iteration run, in `examples/`, and nothing else about how well it works.

![The design loop: a JSON spec is rendered to HTML, measured for contrast, layout symmetry and accessibility score, and three fixed rules edit the spec.](assets/figures/loop-light.svg)

## What it does

The spec is a small JSON file: four layout percentages and one hex colour per region (header, sidebar, content, footer). Each iteration renders the spec to HTML, scores the HTML with `metrics.py`, and applies up to three fixed rules in `DesignAgent.think`:

- when layout symmetry is below 0.9, the layout percentages move 5 points toward their mean;
- when average contrast is below 4.5, the colours move toward black or white;
- when the accessibility score is below 70, it either repeats the contrast step, balances the layout, or lightens the colours with a small random jitter.

The jitter is not seeded, so two runs of the same spec differ in detail. Nothing is learned between iterations or runs.

## What was measured

The recorded run in `examples/metrics_history.json` (from `examples/spec_initial.json`, ten iterations, HTML in `examples/iteration_N.html`):

| Metric | Iteration 0 | Iteration 9 |
|---|---|---|
| Layout symmetry (0 to 1) | 0.819 | 0.916 |
| Average contrast ratio | 10.71 | 18.39 |
| Accessibility score (0 to 100) | 48 | 48 |

The accessibility score dipped to 45 in between. Contrast was already above the 4.5 threshold at the start, so a higher contrast ratio is not by itself a better page. This is one run; no other result is recorded in the repository.

## Next

- [Installation](getting-started/installation.md)
- [Quick Start](getting-started/quick-start.md)
- [Architecture](architecture.md)
- [API Reference](reference.md)
- [Research](research.md)
