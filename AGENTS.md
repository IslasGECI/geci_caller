# AGENTS.md

## Public interface

- The public interface is the installed `geci-caller` CLI: its commands and their `--options`. Its elements are documented in `DOCS.md`; changes to them are recorded in `CHANGELOG.md`.

## Verification

- `make check` runs `black --check --line-length 100`, `flake8 --max-line-length 100`, and `mypy` over both `geci_caller` and `tests` (`Makefile`).
- `make coverage` runs `clean`, `install`, then `pytest --cov=geci_caller --cov-report=xml --verbose` and `coverage report --show-missing`; `make all` chains `check coverage mutants` (`Makefile`).
- `make setup` chains `clean` and `install`; `clean` deletes caches, `*.egg-info`, `.mutmut-cache`, and `coverage.xml` (`Makefile`).
- `make init_git` adds `/workdir` to Git's global `safe.directory` and sets author identity; required before Git commands in this environment (`Makefile`).
- CI builds the Docker image, runs `make check` in it, runs `docker compose run islasgeci make coverage`, and only from `develop` publishes the Docker image and PyPI package while force-updating the `latest` tag (`.github/workflows/actions.yml`).

## Boundaries and conventions

- Entry point: `[project.scripts] geci-caller = "geci_caller.cli:cli"`; commands are `@cli.command()` functions in `geci_caller/cli.py` (`pyproject.toml`, `geci_caller/cli.py`).
- `geci_caller/__init__.py` reads `__version__` from installed metadata, so a `pyproject.toml` version change needs `make install` before `geci-caller version` reflects it (`geci_caller/__init__.py`, `Makefile`).
- Buffer/response I/O helpers live in `geci_caller/files_and_buffer_helpers.py`; `geci_caller/run_stan_endpoint.py::call_bayesian_model` posts to the traps-and-cameras model endpoint and is referenced only by `tests/test_run_stan_endpoint.py` (`geci_caller/`, `tests/`).
- Command and option names are kebab-case (`geci-caller --help`, `tests/test_cli.py`).
- Tests call live APIs at `http://islasgeci.org:100` and `:200`; no HTTP mocking is used (`geci_caller/cli.py`, `tests/test_cli.py`).
- Tests write generated files into the repository root, for example `posteriors.csv`, `figure.png`, and `cumulative_by_flight.png`; those files are untracked (`tests/test_cli.py`, `git status --porcelain`).
- `geci_caller/call_api.py` defines only `construct_entrypoint_url`; no production code imports it (`geci_caller/`, `tests/test_call_api.py`).
- Deprecated commands use `@cli.command(deprecated=True)` plus `warnings.warn(..., DeprecationWarning)`; Click's stderr notice is not a Python warning, so tests assert both stderr and `pytest.warns` (`geci_caller/cli.py`, `tests/test_cli.py`).
- `Makefile` targets `red`, `green`, and `refactor` run `format` and `pytest`, then auto-commit on success and restore files on failure (`Makefile`).
- Those same targets end with `chmod g+w -R .` (`Makefile`).

## Preserved constraints

- `requires-python = ">=3.9"` (`pyproject.toml`).
- `LICENSE` and the `pyproject.toml` classifier are both AGPL-3.0 (`LICENSE`, `pyproject.toml`).
