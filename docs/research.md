# Research

## Question

Can a design be improved by a loop that measures the page and edits the design by rule? DesignLoop AI tests the smallest version of that: a spec of layout percentages and colours is rendered to HTML, scored for contrast, layout symmetry and accessibility, and edited by three fixed rules.

## What the code is

- The state is the HTML text of the page, not a screenshot. No image is read by the main loop.
- The "feedback" is five scoring functions in `metrics.py` (see the [API reference](reference.md)).
- The "policy" is the set of fixed rules in `DesignAgent.think`. It does not learn, and it uses no reinforcement learning, language model or diffusion model.
- Rendering comes from `html_generator`, which is not in this repository (see [Installation](getting-started/installation.md)).

## What was measured

One recorded run of 10 iterations, in `examples/metrics_history.json`, started from `examples/spec_initial.json`:

| Metric | Iteration 0 | Iteration 9 |
|---|---|---|
| Layout symmetry | 0.819 | 0.916 |
| Average contrast ratio | 10.71 | 18.39 |
| Accessibility score | 48 | 48 |

The accessibility score did not improve (it dipped to 45 in between). The starting contrast was already above the 4.5 threshold, so the rise in contrast does not mean a better page. Symmetry and contrast are proxies computed from the HTML text; no person or model judged the pages.

## What was not measured

- No comparison with a random edit or a hand-tuned design.
- No second spec, no repeated runs with a recorded spread (the jitter is unseeded, so runs differ).
- No claim about visual quality, usability or generalisation to other pages.
- No visual feedback of any kind: nothing reads a rendered image.

## Related ideas

Generative tools such as text-to-image models and text-to-code assistants, and agent frameworks, are the context in which this experiment was written. This repository does not compare against any of them.

## Reference

[1] Goodfellow, I., Pouget-Abadie, J., Mirza, M., Xu, B., Warde-Farley, D., Ozair, S., Courville, A., & Bengio, Y. (2014). Generative Adversarial Nets. *Advances in Neural Information Processing Systems 27*.
