# Quick Start

Complete [Installation](installation.md) first. All commands run from the root of the checkout.

## Project structure

- `metrics.py`: five scoring functions that read an HTML string.
- `agent_designer.py`: `DesignIterationEnvironment` (the spec and the metrics history) and `DesignAgent` (`observe`, `think`, `act`).
- `main.py`: the iteration loop, `run_iteration_loop`.
- `examples/`: `spec_initial.json`, and one recorded run (`iteration_N.html`, `metrics_history.json`).
- `tests/`: pytest tests.

## Score some HTML

This needs only `metrics.py`:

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

Contrast is the WCAG 2.1 ratio from gamma-corrected relative luminance, 1.0 to 21.0. Symmetry is 0.0 to 1.0, from the variance of the regions' flex or height proportions.

## Run the loop

After the `sources/` step:

```bash
python main.py
```

It runs 10 iterations from `examples/spec_initial.json`, logs one line of metrics per iteration, and overwrites `examples/iteration_0.html` to `iteration_9.html` and `examples/metrics_history.json`, which are the recorded run. Copy or commit them first if you want to keep them. `run_iteration_loop(num_iterations=7, spec_path=...)` in `main.py` takes 5 to 10 iterations.

## Use the environment directly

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
