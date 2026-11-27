"""Pages that exercise browser features: JS alerts, iframes and multiple windows."""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as ec

from pages.base_page import BasePage


class JavaScriptAlertsPage(BasePage):
    path = "/javascript_alerts"
    RESULT = (By.ID, "result")

    def _trigger(self, label: str) -> None:
        self.click((By.XPATH, f"//button[normalize-space()='{label}']"))

    def _alert(self):  # noqa: ANN202 - selenium's Alert type is not worth importing here
        return self.wait.until(ec.alert_is_present())

    def accept_alert(self) -> str:
        self._trigger("Click for JS Alert")
        self._alert().accept()
        return self.text_of(self.RESULT)

    def confirm(self, accept: bool) -> str:
        self._trigger("Click for JS Confirm")
        alert = self._alert()
        alert.accept() if accept else alert.dismiss()
        return self.text_of(self.RESULT)

    def prompt(self, text: str | None) -> str:
        """Answer the prompt with `text`; None dismisses it."""
        self._trigger("Click for JS Prompt")
        alert = self._alert()
        if text is None:
            alert.dismiss()
        else:
            alert.send_keys(text)
            alert.accept()
        return self.text_of(self.RESULT)


class IframePage(BasePage):
    path = "/iframe"
    FRAME = (By.ID, "mce_0_ifr")
    BODY = (By.ID, "tinymce")

    def replace_text(self, text: str) -> None:
        self.wait.until(ec.frame_to_be_available_and_switch_to_it(self.FRAME))
        try:
            body = self.visible(self.BODY)
            body.click()
            body.send_keys(Keys.CONTROL, "a")
            body.send_keys(Keys.DELETE)
            body.send_keys(text)
        finally:
            self.driver.switch_to.default_content()

    def editor_text(self) -> str:
        self.wait.until(ec.frame_to_be_available_and_switch_to_it(self.FRAME))
        try:
            return self.text_of(self.BODY)
        finally:
            self.driver.switch_to.default_content()


class WindowsPage(BasePage):
    path = "/windows"
    LINK = (By.LINK_TEXT, "Click Here")
    HEADING = (By.TAG_NAME, "h3")

    def __init__(self, driver: WebDriver, base_url: str) -> None:
        super().__init__(driver, base_url)
        self.original = ""

    def open_new_window(self) -> None:
        self.original = self.driver.current_window_handle
        self.click(self.LINK)
        self.wait.until(ec.number_of_windows_to_be(2))
        new_handle = next(h for h in self.driver.window_handles if h != self.original)
        self.driver.switch_to.window(new_handle)

    def heading(self) -> str:
        return self.text_of(self.HEADING)

    def back_to_original(self) -> None:
        self.driver.close()
        self.driver.switch_to.window(self.original)
