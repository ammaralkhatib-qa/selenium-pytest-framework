from __future__ import annotations

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.login_page import LoginPage

VALID_USER = "tomsmith"
VALID_PASSWORD = "SuperSecretPassword!"  # public demo credentials published on the site


@pytest.fixture
def login_page(driver: WebDriver, base_url: str) -> LoginPage:
    page = LoginPage(driver, base_url)
    page.open()
    return page


@pytest.mark.smoke
def test_valid_login_and_logout(login_page: LoginPage, driver: WebDriver) -> None:
    login_page.login(VALID_USER, VALID_PASSWORD)
    assert "You logged into a secure area!" in login_page.flash_message()
    assert driver.current_url.endswith("/secure")

    login_page.logout()
    assert "You logged out of the secure area!" in login_page.flash_message()
    assert driver.current_url.endswith("/login")


@pytest.mark.parametrize(
    ("username", "password", "expected_message"),
    [
        pytest.param("nobody", VALID_PASSWORD, "Your username is invalid!", id="unknown-user"),
        pytest.param(VALID_USER, "wrong", "Your password is invalid!", id="wrong-password"),
        pytest.param(
            "TOMSMITH", VALID_PASSWORD, "Your username is invalid!", id="username-is-case-sensitive"
        ),
        pytest.param("", "", "Your username is invalid!", id="both-empty"),
        pytest.param(VALID_USER, "", "Your password is invalid!", id="empty-password"),
        pytest.param(
            " " + VALID_USER, VALID_PASSWORD, "Your username is invalid!", id="leading-space"
        ),
    ],
)
def test_invalid_login_is_rejected(
    login_page: LoginPage, driver: WebDriver, username: str, password: str, expected_message: str
) -> None:
    login_page.login(username, password)
    assert expected_message in login_page.flash_message()
    assert driver.current_url.endswith("/login")


def test_secure_area_requires_login(driver: WebDriver, base_url: str) -> None:
    driver.get(f"{base_url}/secure")
    page = LoginPage(driver, base_url)
    assert "You must login to view the secure area!" in page.flash_message()
