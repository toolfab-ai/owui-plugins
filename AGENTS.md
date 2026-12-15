# Agents

This is a uv workspace monorepo for Open WebUI plugins.
Each plugin lives under `plugins/*/` and is its own `uv`-managed package.

## Project-level config

- `pyproject.toml` — workspace root, dev dependencies, tool config (ruff, pytest)
- `conftest.py` — shared pytest fixtures and markers (`integration`, `unit`)
- `tests/` — shared/integration tests

## Development Guidelines
- [plugin_development](docs/plugin_development.md)
- [valves_conventions](docs/valves_conventions.md)
- [plugin_qa](docs/plugin_qa.md)
- [plugin_readme_template](docs/plugin_readme_template.md)
- [plugin_meta_template](docs/plugin_meta_template)
- [release](docs/release.md)

## Branching and Pipeline

- `trunk` is protected. Changes land only through a pull request, and the three required CI checks must pass.
- Do feature work on a separate branch (e.g. `feat/<name>`). Do not push directly to `trunk`.
- Do not open a pull request unless the user asks for one.

### Pre-push hook

`.pre-commit-config.yaml` runs on commit: `ruff --fix` and `ruff-format`. On push it runs `scripts/run_tests_for_changes.py`: changes inside `plugins/<name>/` run that plugin's tests, changes to core files (`conftest.py`, `pyproject.toml`, `tests/`, `.pre-commit-config.yaml`) run all unit tests, and other changes skip tests.

### CI (`.github/workflows/ci.yml`)

Runs on pull requests and on pushes to `trunk`. Jobs run in order:

1. **lint**: `ruff check .`, `ruff format --check .`, `scripts/validate_plugin.py`
2. **validate-builds** (needs lint): builds each `plugins/*/build.py` with `--skip-tests`
3. **unit-tests** (needs validate-builds): builds plugins, then `pytest -m unit -x`
4. **integration-tests** (needs unit-tests): installs `podman-compose`, pre-pulls `ghcr.io/open-webui/open-webui:main`, runs `pytest -m integration -x`, then `podman compose -f tests/compose.yml down -v` (always runs)

### Release (`.github/workflows/release.yml`)

Triggered by pushing a tag matching `*/v*` (e.g. `memory-islands/v0.2.0`). Builds the plugin, generates the release body, and creates the GitHub Release. Maintainers only; see [release](docs/release.md).

