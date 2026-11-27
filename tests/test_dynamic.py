from __future__ import annotations

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.dynamic_pages import DynamicControlsPage, DynamicLoadingPage


@pytest.mark.parametrize(
    "example", [pytest.param(1, id="hidden-element"), pytest.param(2, id="rendered-after-click")]
)
def test_dynamic_loading_waits_for_result(driver: WebDriver, base_url: str, example: int) -> None:
    page = DynamicLoadingPage(driver, base_url, example=example)
    page.open()
    assert page.start_and_wait_for_result() == "Hello World!"


def test_dynamic_controls_checkbox(driver: WebDriver, base_url: str) -> None:
    page = DynamicControlsPage(driver, base_url)
    page.open()
    assert page.remove_checkbox() == "It's gone!"
    assert page.add_checkbox() == "It's back!"


def test_dynamic_controls_input_toggle(driver: WebDriver, base_url: str) -> None:
    page = DynamicControlsPage(driver, base_url)
    page.open()
    assert page.input_enabled() is False
    assert page.enable_input() == "It's enabled!"
    assert page.input_enabled() is True
    assert page.disable_input() == "It's disabled!"
