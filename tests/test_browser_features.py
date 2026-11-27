from __future__ import annotations

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.browser_pages import IframePage, JavaScriptAlertsPage, WindowsPage


@pytest.fixture
def alerts(driver: WebDriver, base_url: str) -> JavaScriptAlertsPage:
    page = JavaScriptAlertsPage(driver, base_url)
    page.open()
    return page


def test_js_alert_accept(alerts: JavaScriptAlertsPage) -> None:
    assert alerts.accept_alert() == "You successfully clicked an alert"


@pytest.mark.parametrize(
    ("accept", "expected"),
    [(True, "You clicked: Ok"), (False, "You clicked: Cancel")],
    ids=["accept", "dismiss"],
)
def test_js_confirm(alerts: JavaScriptAlertsPage, accept: bool, expected: str) -> None:
    assert alerts.confirm(accept) == expected


@pytest.mark.parametrize(
    ("answer", "expected"),
    [
        ("hello", "You entered: hello"),
        ("", "You entered:"),
        (None, "You entered: null"),
    ],
    ids=["text", "empty-text", "dismissed"],
)
def test_js_prompt(alerts: JavaScriptAlertsPage, answer: str | None, expected: str) -> None:
    assert alerts.prompt(answer) == expected


def test_iframe_editor_accepts_text(driver: WebDriver, base_url: str) -> None:
    page = IframePage(driver, base_url)
    page.open()
    page.replace_text("Typed inside an iframe")
    assert page.editor_text() == "Typed inside an iframe"


def test_link_opens_new_window(driver: WebDriver, base_url: str) -> None:
    page = WindowsPage(driver, base_url)
    page.open()
    page.open_new_window()
    assert page.heading() == "New Window"
    assert driver.title == "New Window"

    page.back_to_original()
    assert page.heading() == "Opening a new window"
