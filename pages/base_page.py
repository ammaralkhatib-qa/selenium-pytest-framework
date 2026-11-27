"""Base page object: every interaction goes through explicit waits."""

from __future__ import annotations

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

Locator = tuple[str, str]
DEFAULT_TIMEOUT = 10


class BasePage:
    path = "/"

    def __init__(self, driver: WebDriver, base_url: str, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path: str | None = None) -> None:
        self.driver.get(f"{self.base_url}{path or self.path}")

    def visible(self, locator: Locator) -> WebElement:
        return self.wait.until(ec.visibility_of_element_located(locator))

    def present_all(self, locator: Locator) -> list[WebElement]:
        return self.wait.until(ec.presence_of_all_elements_located(locator))

    def click(self, locator: Locator) -> None:
        self.wait.until(ec.element_to_be_clickable(locator)).click()

    def type(self, locator: Locator, text: str) -> None:
        field = self.visible(locator)
        field.clear()
        field.send_keys(text)

    def text_of(self, locator: Locator) -> str:
        return self.visible(locator).text.strip()

    def wait_until_invisible(self, locator: Locator) -> None:
        self.wait.until(ec.invisibility_of_element_located(locator))
