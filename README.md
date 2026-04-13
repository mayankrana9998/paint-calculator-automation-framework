# Paint Calculator Automation Framework

A QA-focused Python project for calculating paint requirements with production-style test coverage.

## Project Structure

```text
paint_calculator/
  __init__.py
  app.py
  calculator.py
  templates/
    index.html
tests/
  unit/
    test_calculator.py
  e2e/
    conftest.py
    test_valid_flow.py
    test_invalid_inputs.py
    test_multiple_rooms.py
run.py
pytest.ini
playwright.config.py
requirements.txt
TEST_PLAN.md
```

## Setup

1. Create and activate virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Install Playwright browser binaries:
   ```bash
   python -m playwright install chromium
   ```

## Run the App

```bash
python run.py
```

Open: `http://127.0.0.1:5000`

## Run Tests

Run all tests:
```bash
pytest
```

Run only unit tests:
```bash
pytest tests/unit
```

Run only Playwright E2E tests:
```bash
pytest tests/e2e
```

## Notes

- Unit tests validate business logic and input validation.
- E2E tests validate real user flows with browser automation.
- By default, E2E suite starts the app automatically via `run.py`.
- To run E2E against an already-running server:
  ```bash
  PAINT_E2E_EXTERNAL_SERVER=1 PAINT_APP_URL=http://127.0.0.1:5000 pytest tests/e2e
  ```
