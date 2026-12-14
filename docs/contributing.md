# Contributing

## Development setup

The repository is a set of top-level modules, not an installable package: `pip install -e ".[dev]"` fails because the build configuration names no package. Clone it and install the dependencies directly:

```bash
git clone https://github.com/Automate-Capture/design-loop-ai.git
cd design-loop-ai
pip install beautifulsoup4 pytest
```

Supply the `sources/0c16ae7e/` folder as described in [Installation](getting-started/installation.md) to import `agent_designer` and `main`.

## Running tests

```bash
pytest tests/
```

Without the `sources/` folder, most test files fail at collection with `ModuleNotFoundError`. With it, some test files still fail: they import names that `metrics.py` no longer has (`srgb_to_linear`, `calculate_harmony_score`, `calculate_symmetry_score`), a module named `agent` that is not in the repository, or `numpy`. Those tests describe an earlier version of the code and have not been updated.

## Code style

- Follow PEP 8 conventions.
- Add type hints to function signatures.
- Write docstrings for public functions.
- Include unit tests for new functionality.

## Pull request process

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/your-feature`).
3. Make your changes with tests.
4. Run the test suite: `pytest tests/`.
5. Commit with a descriptive message.
6. Push and open a pull request.

## Reporting issues

Please include:

- Description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Python version and OS
