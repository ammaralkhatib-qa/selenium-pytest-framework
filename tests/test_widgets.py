from __future__ import annotations

from pathlib import Path

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.widgets_page import (
    CheckboxesPage,
    DragAndDropPage,
    DropdownPage,
    HoversPage,
    UploadPage,
)

SAMPLE_FILE = Path(__file__).parent.parent / "data" / "upload_sample.txt"


def test_checkboxes_can_be_toggled(driver: WebDriver, base_url: str) -> None:
    page = CheckboxesPage(driver, base_url)
    page.open()
    assert page.states() == [False, True]  # documented initial state

    page.set_state(0, True)
    page.set_state(1, False)
    assert page.states() == [True, False]


@pytest.mark.parametrize("option", ["Option 1", "Option 2"])
def test_dropdown_selection(driver: WebDriver, base_url: str, option: str) -> None:
    page = DropdownPage(driver, base_url)
    page.open()
    assert page.selected() == "Please select an option"
    assert page.options()[1:] == ["Option 1", "Option 2"]

    page.choose(option)
    assert page.selected() == option


@pytest.mark.parametrize("index", [0, 1, 2])
def test_hover_reveals_user_caption(driver: WebDriver, base_url: str, index: int) -> None:
    page = HoversPage(driver, base_url)
    page.open()
    assert page.hover_user(index) == f"name: user{index + 1}"
    assert page.profile_link_of(index).endswith(f"/users/{index + 1}")


def test_file_upload(driver: WebDriver, base_url: str) -> None:
    page = UploadPage(driver, base_url)
    page.open()
    assert page.upload(SAMPLE_FILE) == SAMPLE_FILE.name


def test_drag_and_drop_swaps_columns(driver: WebDriver, base_url: str) -> None:
    page = DragAndDropPage(driver, base_url)
    page.open()
    assert page.headers() == ["A", "B"]

    page.drag_a_onto_b()
    page.wait.until(lambda _: page.headers() == ["B", "A"])
