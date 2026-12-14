# Installation

The repository is not on PyPI, and the code is a set of top-level modules (`metrics`, `agent_designer`, `main`), not a package. Clone it and run Python from the checkout. The only dependency is BeautifulSoup.

```bash
git clone https://github.com/Automate-Capture/design-loop-ai.git
cd design-loop-ai
pip install beautifulsoup4
```

`metrics.py` needs nothing else.

## The `sources/` folder

`agent_designer.py` and `main.py` import `html_generator` from `sources/0c16ae7e/` when they load. That folder is not in this repository, so without it they fail with `ModuleNotFoundError`. It holds `html_generator.py`, `output_writer.py` and `types.py`. The [design2web](https://github.com/Automate-Capture/design2web) repository has files with those names. With a design2web checkout next to this one:

```bash
mkdir -p sources/0c16ae7e
cp ../design2web/html_generator.py ../design2web/output_writer.py ../design2web/types.py sources/0c16ae7e/
```

## Requirements

- Python 3.10 or newer
- `beautifulsoup4` (version 4.12 or newer)
- For development: `pytest`. Part of the test suite no longer matches the code (see [Contributing](../contributing.md)).

`design_agent.py` and `iterative_design.py` import a `ReasoningAgent` from a module named `agent` and a module named `project_types`. Neither is in the repository, so those two files cannot be imported here.
