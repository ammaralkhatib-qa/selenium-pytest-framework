# selenium-pytest-framework

[![Selenium tests](https://github.com/ammaralkhatib-qa/selenium-pytest-framework/actions/workflows/selenium.yml/badge.svg)](https://github.com/ammaralkhatib-qa/selenium-pytest-framework/actions/workflows/selenium.yml)

A small, readable UI test automation framework: **Selenium WebDriver + Python + pytest**, built with the Page Object Model and run against the public practice site [the-internet.herokuapp.com](https://the-internet.herokuapp.com).

## What this shows

- **Page Object Model**: locators and actions live in `pages/`, tests contain only intent and assertions.
- **Explicit waits only**: a single `BasePage` wraps `WebDriverWait`; there is no `time.sleep` anywhere.
- **Fixtures and CLI options**: a fresh browser per test, `--browser chrome|firefox`, headless by default, `--headed` to watch it run.
- **Data-driven tests**: login (valid, unknown user, wrong password, case sensitivity, empty fields, leading space), dropdown options, hover users, alert answers.
- **Hard-to-automate widgets**: JavaScript alert/confirm/prompt, iframe (TinyMCE editor), multiple windows, HTML5 drag and drop (via dispatched DataTransfer events, because WebDriver's native drag does not fire them), file upload, hover.
- **Sorting verified in code**: tables are sorted by clicking the header, then the test re-sorts the visible values in Python (including dues as numbers, not strings) and compares, in both directions.
- **Failure evidence**: on a failing test a screenshot is saved to `reports/` and embedded in the pytest-html report.
- **Quality gates**: type hints, `ruff` and `black` config, lint step in CI.
- **CI**: GitHub Actions on Ubuntu with headless Chrome; the HTML report is uploaded as an artifact.

![pytest-html report](docs/report.png)

## Result of the last local run

Two consecutive full runs on headless Chrome (Windows, Python 3.12, Selenium 4.54, pytest 9.2): **34 passed, 0 failed** both times (9m13s and 4m54s; the practice site's response time varies). `ruff` and `black --check` are clean.

## Project structure

```
pages/            Page objects (base_page.py holds all wait logic)
tests/            test_authentication, test_widgets, test_dynamic,
                  test_browser_features, test_tables
data/             Test data (file used by the upload test)
conftest.py       driver fixture, CLI options, screenshot-on-failure hook
pytest.ini        base_url, report options, markers
pyproject.toml    ruff and black configuration
.github/workflows/selenium.yml
```

## How to run

Requires Python 3.12 and Chrome (or Firefox). Selenium Manager downloads the matching driver automatically.

```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

pytest                          # headless Chrome, report in reports/report.html
pytest --headed                 # watch the browser
pytest --browser firefox        # run on Firefox
pytest -k tables                # a subset
pytest -m smoke                 # quick sanity test

ruff check . && black --check .
```

## Notes and design decisions

- A new driver per test keeps tests independent and safe to reorder, at the cost of speed. The site is also slow at times, so a full run takes several minutes.
- The drag and drop page relies on HTML5 events; the JavaScript helper is isolated in `DragAndDropPage` so the rest of the suite stays pure WebDriver.
- Only public demo credentials published by the practice site are used.

