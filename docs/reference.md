# API Reference

Every function below is in a top-level module of the checkout. `agent_designer` and `main` need the `sources/0c16ae7e/` folder (see [Installation](getting-started/installation.md)); `metrics` does not.

## `metrics.py`

| Function | Returns |
|---|---|
| `extract_dom_depth(html_str)` | Maximum nesting depth, as an integer |
| `extract_contrast_ratios(html_str)` | Dict of element name to contrast ratio, for inline styles and CSS classes, hex and `rgb()` colours |
| `calculate_layout_symmetry(html_str)` | Float from 0.0 to 1.0 |
| `calculate_accessibility_score(html_str)` | Float from 0 to 100: `html`, `head`, `body`, `title` +10 each; `h1`, `nav`, `main`, `footer` +5 each; contrast pairs at 4.5:1 or better +2 each and -1 for the rest; image alt text +5 each (max 20); form labels +5 each (max 20); correct heading order +10 |
| `extract_responsive_breakpoints(html_str)` | Sorted list of media-query widths, for example `[480, 768]` |

These are deterministic: the same HTML gives the same numbers.

```python
from metrics import extract_contrast_ratios

html = '<div style="background-color: #FFFFFF; color: #000000;">High contrast</div>'
print(extract_contrast_ratios(html))   # {'element_0_text_bg': 21.0}
```

## `agent_designer.py`

### `DesignIterationEnvironment`

`DesignIterationEnvironment(initial_spec=None)` holds the design spec and the metrics history.

| Method | Purpose |
|---|---|
| `get_state()` | The current spec and history |
| `apply_spec_modifications(modifications)` | Validates and applies changes to `colors` and `layout_regions` |
| `record_iteration(metrics)` | Appends a metrics dict to `metrics_history` |

```python
from agent_designer import DesignIterationEnvironment

env = DesignIterationEnvironment()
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

### `DesignAgent`

`DesignAgent()` has three methods, called in this order by the loop:

- `observe(html_str)` returns the metrics of the HTML;
- `think()` returns proposed spec modifications from the fixed rules;
- `act(modifications, env)` applies them to the environment and returns the new HTML.

## `main.py`

| Function | Purpose |
|---|---|
| `run_iteration_loop(num_iterations=7, spec_path="examples/spec_initial.json")` | Runs 5 to 10 iterations and returns `{'success', 'iterations', 'improved_metrics'}` |
| `load_initial_spec(spec_path)` | Reads the spec JSON |
| `generate_initial_html(spec, iteration_count=0)` | Renders a spec to HTML |
| `save_metrics_history(metrics_history, output_path)` | Writes the history JSON |

`python main.py` runs 10 iterations and overwrites `examples/iteration_*.html` and `examples/metrics_history.json`.
