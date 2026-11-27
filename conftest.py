"""Shared fixtures and reporting hooks."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

REPORTS_DIR = Path(__file__).parent / "reports"


def pytest_addoption(parser: pytest.Parser) -> None:
    group = parser.getgroup("selenium-framework")
    group.addoption("--browser", choices=("chrome", "firefox"), default="chrome")
    group.addoption(
        "--headed", action="store_true", help="Show the browser window (default: headless)."
    )
    parser.addini(
        "base_url", "Application under test", default="https://the-internet.herokuapp.com"
    )


def _build_driver(browser: str, headless: bool) -> WebDriver:
    if browser == "firefox":
        ff_options = webdriver.FirefoxOptions()
        if headless:
            ff_options.add_argument("-headless")
        return webdriver.Firefox(options=ff_options)
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,1000")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(options=options)


@pytest.fixture(scope="session")
def base_url(pytestconfig: pytest.Config) -> str:
    return str(pytestconfig.getini("base_url")).rstrip("/")


@pytest.fixture
def driver(request: pytest.FixtureRequest) -> Iterator[WebDriver]:
    """A fresh browser per test, so tests stay independent."""
    browser = request.config.getoption("--browser")
    headless = not request.config.getoption("--headed")
    web_driver = _build_driver(browser, headless)
    request.node.driver = web_driver
    yield web_driver
    web_driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo) -> Iterator[None]:
    """Attach a screenshot to the HTML report when a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    web_driver = getattr(item, "driver", None)
    if web_driver is None:
        return
    REPORTS_DIR.mkdir(exist_ok=True)
    name = item.nodeid.replace("/", "_").replace("::", "__").replace("[", "_").replace("]", "")
    (REPORTS_DIR / f"{name}.png").write_bytes(web_driver.get_screenshot_as_png())
    report.extras = [
        *getattr(report, "extras", []),
        extras.image(web_driver.get_screenshot_as_base64(), mime_type="image/png"),
    ]
