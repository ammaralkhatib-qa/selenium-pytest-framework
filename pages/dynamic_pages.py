"""Pages whose content changes after load: dynamic loading and dynamic controls."""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec

from pages.base_page import BasePage


class DynamicLoadingPage(BasePage):
    START = (By.CSS_SELECTOR, "#start button")
    LOADING = (By.ID, "loading")
    FINISH = (By.ID, "finish")

    def __init__(self, *args: object, example: int, **kwargs: object) -> None:
        super().__init__(*args, **kwargs)  # type: ignore[arg-type]
        self.path = f"/dynamic_loading/{example}"

    def start_and_wait_for_result(self) -> str:
        self.click(self.START)
        self.wait.until(ec.visibility_of_element_located(self.LOADING))
        return self.wait.until(
            ec.visibility_of_element_located((By.CSS_SELECTOR, "#finish h4"))
        ).text


class DynamicControlsPage(BasePage):
    path = "/dynamic_controls"
    CHECKBOX = (By.CSS_SELECTOR, "#checkbox-example #checkbox")
    CHECKBOX_BUTTON = (By.CSS_SELECTOR, "#checkbox-example button")
    INPUT = (By.CSS_SELECTOR, "#input-example input")
    INPUT_BUTTON = (By.CSS_SELECTOR, "#input-example button")
    MESSAGE = (By.ID, "message")

    def remove_checkbox(self) -> str:
        self.click(self.CHECKBOX_BUTTON)
        self.wait_until_invisible(self.CHECKBOX)
        return self.text_of(self.MESSAGE)

    def add_checkbox(self) -> str:
        self.click(self.CHECKBOX_BUTTON)
        self.visible(self.CHECKBOX)
        return self.text_of(self.MESSAGE)

    def enable_input(self) -> str:
        self.click(self.INPUT_BUTTON)
        self.wait.until(ec.element_to_be_clickable(self.INPUT))
        return self.text_of(self.MESSAGE)

    def disable_input(self) -> str:
        self.click(self.INPUT_BUTTON)
        self.wait.until(lambda d: not d.find_element(*self.INPUT).is_enabled())
        return self.text_of(self.MESSAGE)

    def input_enabled(self) -> bool:
        return self.visible(self.INPUT).is_enabled()
