#!/usr/bin/env python3
"""Figures for the README. Run: python3 figures.py  (writes next to this folder)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figkit import Fig  # noqa: E402

OUT = Path(__file__).resolve().parent.parent


def loop() -> Fig:
    """One pass of the design loop, with the numbers recorded in examples/."""
    f = Fig(
        800, 440,
        "The design loop: a JSON spec of layout percentages and colours is rendered to HTML, "
        "measured on the HTML text for contrast, layout symmetry and accessibility score, and "
        "three fixed rules edit the spec, which is then rendered again. In the recorded run "
        "of ten iterations the symmetry went from 0.819 to 0.916 and the average contrast "
        "from 10.71 to 18.39, while the accessibility score stayed at 48.",
    )
    f.tag(20, 22, "One pass of the loop")
    w, gap, x0, y, h = 170, 24, 20, 70, 56
    items = [
        ("Spec", "spec_initial.json", "plain",
         "Layout percentages (header 85, content 70, footer 5, sidebar 30) and a grey for each region."),
        ("Render", "html_generator.py", "plain",
         "generate_html_structure and generate_css write iteration_0.html. Not in this repository: design2web has it."),
        ("Observe", "metrics.py", "plain",
         "Reads the HTML text, not a screenshot. Iteration 0: contrast 10.71, symmetry 0.819, accessibility 48."),
        ("Think", "agent_designer.py", "accent",
         "Three fixed rules. Symmetry under 0.9: move the layout percentages 5 points toward their mean. "
         "Contrast under 4.5: push colours toward black or white. Accessibility under 70: lighten colours."),
    ]
    ids = []
    for i, (t, s, k, n) in enumerate(items):
        x = x0 + i * (w + gap)
        f.box(x, y, w, h, t, s, kind=k, id=f"b{i}")
        f.text(x + 2, y + h + 22, n, "note", width=w - 4)
        ids.append(f"b{i}")
    for a, b in zip(ids, ids[1:]):
        f.link(a, b)
    xr = x0 + 3 * (w + gap) + w / 2
    xl = x0 + w / 2
    f.arrow((xr, y), (xl, y), via=[(xr, 52), (xl, 52)], _ends=("b3", "b0"))
    f.text((xr + xl) / 2, 44, "act: edit the spec, render again", "note", "middle")

    f.group(20, 296, 760, 96, "recorded run, 10 iterations: examples/metrics_history.json", id="rec")
    cols = [
        (40, "Layout symmetry", "0.819  to  0.916"),
        (300, "Average contrast ratio", "10.71  to  18.39"),
        (560, "Accessibility score", "48  to  48"),
    ]
    for x, label, val in cols:
        f.text(x, 342, label, "label")
        f.text(x, 366, val, "value")
    f.text(20, 420, "Two numbers rose. The accessibility score did not move.", "say")
    return f


if __name__ == "__main__":
    print(loop().save(OUT / "loop"))
