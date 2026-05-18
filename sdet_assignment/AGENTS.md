# AI Agent Instructions for this Repository

This repository is a small SDET assignment using Python, `pytest`, Playwright, and `requests`.

## Key facts

- Tests are organized under `api_tests/` and `ui_tests/`.
- API tests use `requests` and simple assertions.
- UI tests use Playwright with `sync_playwright()` and browser automation.
- The project has no dedicated Python package layout or `src/` package.
- The repository currently does not define custom pytest fixtures or hooks.

## Common tasks

- Install dependencies: `pip install -r requirements.txt`
- Install Playwright browsers: `playwright install`
- Run API tests: `pytest api_tests -v`
- Run UI tests: `pytest ui_tests -v`

## Conventions

- Keep test files named `test_*.py`.
- Place API tests in `api_tests/` and UI tests in `ui_tests/`.
- Keep UI flows simple and stable; use explicit locators and close the browser when done.
- Use the README for commands and higher-level context rather than duplicating it.

## Guidance for AI agents

- Prefer minimal, direct changes aligned with the visible repo structure.
- Do not assume a larger framework or package structure exists.
- If adding tests, follow the existing directory organization and naming.
- For browser-based UI tests, maintain the existing Playwright style.
- Keep changes small and easy to validate with `pytest`.

## Documentation

- Refer to `README.md` for installation and test execution instructions.
