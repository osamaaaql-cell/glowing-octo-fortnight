# glowing-octo-fortnight

Minimal scaffold for the `glowing-octo-fortnight` project — a starting point
with a Python package layout, `LICENSE` (MIT), and essential project files.

Quick start

Run the minimal entrypoint:

```bash
python -m src.main
```

Files added

- `LICENSE` — MIT license
- `.gitignore` — Python ignores
- `requirements.txt` — dependency list placeholder
- `src/` — minimal Python package with `main.py`

Tests and CI

- `dev-requirements.txt` — development dependencies (`pytest`, `pre-commit`)
- `tests/` — basic test suite
- `.github/workflows/ci.yml` — GitHub Actions CI running `pytest`

Quick developer setup

Install dev dependencies and run tests:

```bash
python -m pip install -r dev-requirements.txt
pytest -q
```

