# Architecture

The code is a fixed-rule loop over a design spec. There are no learned models, no image input and no language model: the "feedback" is five scores computed from HTML text.

![The design loop: a JSON spec is rendered to HTML, measured on the HTML text, and three fixed rules edit the spec.](assets/figures/loop-light.svg)

## Module relationships

```mermaid
graph TD
    M[main.py] --> A[agent_designer.py]
    A --> X[metrics.py]
    A --> G["sources/0c16ae7e/html_generator.py (not in this repository)"]
```

## Modules

### `main.py`

`run_iteration_loop(num_iterations=7, spec_path="examples/spec_initial.json")` loads the spec, renders iteration 0, and then repeats observe, think, act for 5 to 10 iterations. It writes `examples/iteration_N.html` and `examples/metrics_history.json`, and reports success when at least two metrics improved by 10 percent or more.

### `agent_designer.py`

- `DesignIterationEnvironment` holds the spec (layout percentages and one hex colour per region), validates changes to it, and keeps the metrics history.
- `DesignAgent.observe(html_str)` computes the metrics from HTML.
- `DesignAgent.think()` applies the fixed rules: layout symmetry below 0.9 moves the layout percentages 5 points toward their mean; average contrast below 4.5 moves colours toward black or white; an accessibility score below 70 repeats the contrast step, balances the layout, or lightens the colours with an unseeded random jitter.
- `DesignAgent.act(modifications, env)` applies the changes to the spec and renders new HTML.

Rendering uses `generate_html_structure` and `generate_css` from `html_generator`, which come from the `sources/0c16ae7e/` folder described in [Installation](getting-started/installation.md).

### `metrics.py`

Five deterministic functions of an HTML string: `extract_dom_depth`, `extract_contrast_ratios`, `calculate_layout_symmetry`, `calculate_accessibility_score` and `extract_responsive_breakpoints`.

### `design_agent.py` and `iterative_design.py`

These import a `ReasoningAgent` from a module named `agent` and a module named `project_types`, neither of which is in the repository, so they cannot be imported here. `iterative_design.py` is an image-driven variant (`improve_design(image_path, ...)`).

## Data flow

1. `main.py` loads the spec and renders the baseline HTML.
2. `observe` scores the HTML with `metrics.py`.
3. `think` reads those scores and proposes spec changes by the rules above.
4. `act` applies the changes and renders the next HTML.
5. The scores are recorded, and the loop repeats.
