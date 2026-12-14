# DesignLoop AI

DesignLoop AI scores a web page's HTML for contrast, layout balance and accessibility, and runs a loop that edits a design spec by fixed rules until those scores move.

**Status.** An experimental implementation, run from a source checkout. The scoring functions in `metrics.py` run on their own. The loop needs a `sources/0c16ae7e/` folder that is not in this repository (see Install). It does not learn and uses no screenshots; it reads the HTML text. The repository records one 10-iteration run, in `examples/`, and nothing else about how well it works.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](pyproject.toml)
[Documentation](https://automate-capture.github.io/design-loop-ai/)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/loop-dark.svg">
    <img src="docs/assets/figures/loop-light.svg" alt="The design loop: a JSON spec of layout percentages and colours is rendered to HTML, measured on the HTML text for contrast, layout symmetry and accessibility score, and three fixed rules edit the spec, which is then rendered again. In the recorded run of ten iterations the symmetry went from 0.819 to 0.916 and the average contrast from 10.71 to 18.39, while the accessibility score stayed at 48." width="820">
  </picture>
</p>

The spec is a small JSON file: four layout percentages and one hex colour per region (header, sidebar, content, footer). Each iteration renders it to HTML, scores the HTML with `metrics.py`, and applies up to three fixed rules in `DesignAgent.think`: when layout symmetry is below 0.9 it moves the layout percentages 5 points toward their mean; when average contrast is below 4.5 it moves colours toward black or white; when the accessibility score is below 70 it either repeats the contrast step, balances the layout, or lightens the colours with a small random jitter. The jitter is not seeded, so two runs of the same spec differ in detail. Nothing is learned between iterations or runs.

The recorded run in `examples/metrics_history.json` (from `examples/spec_initial.json`, ten iterations, HTML in `examples/iteration_N.html`) shows layout symmetry rising from 0.819 to 0.916 and average contrast from 10.71 to 18.39. The accessibility score is 48 at iteration 0 and 48 at iteration 9, with a dip to 45 in between. Contrast was already above the 4.5 threshold at the start, so a higher contrast ratio is not by itself a better page. One further run of the loop with the missing folder supplied gave the same shape (symmetry 0.819 to 0.92, contrast 10.71 to 18.8, accessibility 48 to 48) with different intermediate values; that run is not recorded in the repository.

**Part of a small set.** The missing `sources/0c16ae7e/` folder holds `html_generator.py`, `output_writer.py` and `types.py`; [design2web](https://github.com/Automate-Capture/design2web) has files with those names and the two functions this repository calls, `generate_html_structure` and `generate_css`. With copies of them the loop ran as described above. The `regions` dictionary that `DesignAgent` builds from the spec is design2web's region format, and [design-genai](https://github.com/Automate-Capture/design-genai) and [webgenai](https://github.com/Automate-Capture/webgenai) produce the same format.

## Install

The repository is not on PyPI. Clone it and install BeautifulSoup (the only dependency):

```bash
git clone https://github.com/Automate-Capture/design-loop-ai.git
cd design-loop-ai
pip install beautifulsoup4
```

The repository is `design-loop-ai`; the code is a set of top-level modules (`metrics`, `agent_designer`, `main`), not a package. Run Python from the checkout. Installing the checkout with pip is untested.

`metrics.py` needs nothing else. `agent_designer.py` and `main.py` import `html_generator` from `sources/0c16ae7e/` when they load, so without that folder they fail with `ModuleNotFoundError`. With a [design2web](https://github.com/Automate-Capture/design2web) checkout next to this one:

```bash
mkdir -p sources/0c16ae7e
cp ../design2web/html_generator.py ../design2web/output_writer.py ../design2web/types.py sources/0c16ae7e/
```

## Try it

**Score some HTML** (no other files needed). These calls and their results match one run of this code:

```python
from metrics import (
    calculate_layout_symmetry,
    extract_contrast_ratios,
    extract_dom_depth,
)

print(extract_dom_depth("<html><body><div><div><p>Hello</p></div></div></body></html>"))  # 6

html = '<div style="background-color: #FFFFFF; color: #000000;">High contrast</div>'
print(extract_contrast_ratios(html))   # {'element_0_text_bg': 21.0}

three = """<div class="container">
  <div style="flex: 1">A</div><div style="flex: 1">B</div><div style="flex: 1">C</div>
</div>"""
print(calculate_layout_symmetry(three))  # 1.0
```

Contrast is the WCAG 2.1 ratio from gamma-corrected relative luminance, 1.0 to 21.0. Symmetry is 0.0 to 1.0, from the variance of the regions' flex or height proportions. The accessibility score is 0 to 100 from the weights listed in the Reference.

**Run the loop** (after the `sources/` step above):

```bash
python main.py
```

It runs 10 iterations from `examples/spec_initial.json`, logs one line of metrics per iteration, and **overwrites** `examples/iteration_0.html` to `iteration_9.html` and `examples/metrics_history.json`, which are the recorded run described above. Commit or copy them first if you want to keep them. `run_iteration_loop(num_iterations=7, spec_path=...)` in `main.py` takes 5 to 10 iterations.

## Reference

### Metrics (`metrics.py`)

| Function | Returns |
|---|---|
| `extract_dom_depth(html_str)` | Maximum nesting depth, as an integer |
| `extract_contrast_ratios(html_str)` | Dict of element name to contrast ratio, for inline styles and CSS classes, hex and `rgb()` colours |
| `calculate_layout_symmetry(html_str)` | Float from 0.0 to 1.0 |
| `calculate_accessibility_score(html_str)` | Float from 0 to 100: `html`, `head`, `body`, `title` +10 each; `h1`, `nav`, `main`, `footer` +5 each; contrast pairs at 4.5:1 or better +2 each and -1 for the rest; image alt text +5 each (max 20); form labels +5 each (max 20); correct heading order +10 |
| `extract_responsive_breakpoints(html_str)` | Sorted list of media-query widths, for example `[480, 768]` |

These are deterministic: the same HTML gives the same numbers.

### Environment and agent (`agent_designer.py`)

```python
from agent_designer import DesignIterationEnvironment

env = DesignIterationEnvironment()            # default spec with weak contrast and layout
env.apply_spec_modifications({
    "colors": {"header": ["#000000"]},
    "layout_regions": {"header_height_percent": 15},
})
env.record_iteration({
    "accessibility_score": 65.0,
    "layout_symmetry": 0.8,
    "dom_depth": 4,
    "contrast_ratios": {"header_text_bg": 12.5},
    "avg_contrast_ratio": 12.5,
})
print(env.metrics_history)
```

`DesignAgent` has `observe(html_str)`, `think()` and `act(modifications, env)`; `main.run_iteration_loop` calls them in that order. `agent_designer` is imported on its own only after the `sources/` step.

### Files that cannot run from this repository

`design_agent.py` and `iterative_design.py` (an image-driven variant with `improve_design(image_path, ...)`) import a `ReasoningAgent` from a module named `agent` and a module named `project_types`. Neither is in the repository, so they cannot be imported here.

### Repository layout

```
metrics.py             the five scoring functions
agent_designer.py      DesignIterationEnvironment and DesignAgent (think, act, observe)
main.py                the 10-iteration loop
examples/              spec_initial.json, iteration_N.html, metrics_history.json (one recorded run)
design_agent.py, iterative_design.py   need modules that are not in the repository
tests/                 pytest tests
docs/                  MkDocs site source
paper/                 write-up (see below)
docs/assets/figures/   the figure above, and src/figures.py that rebuilds it
```

### The paper in this repository

`paper/DesignLoop-AI-Young2026.pdf` (source `paper/main.tex`) is the organisation's write-up of this project, not an external paper. It was corrected in December 2026 to describe the fixed-rule loop; the first version described a learned, image-driven agent that the code does not contain. This is one of the organisation's experimental implementations; published code alone does not establish independent reproduction or production readiness.

## Licence

MIT. See [LICENSE](LICENSE).
