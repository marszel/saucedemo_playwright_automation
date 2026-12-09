import pytest
from playwright.sync_api import Page, expect
from config import STANDARD_USER, LOCKED_USER, PASSWORD
from pages.login_page import LoginPage

# TC_001
def test_successful_login(page: Page) -> None:
    login_page = LoginPage(page)

    login_page.navigate()
    login_page.login(STANDARD_USER, PASSWORD)

    expect(page).to_have_url("/inventory.html")

# TC_002, TC_003
@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        (LOCKED_USER, PASSWORD, "Epic sadface: Sorry, this user has been locked out."),
        ("invalid_user", "wrong_password", "Epic sadface: Username and password do not match any user in this service"),
    ],
)
def test_negative_logins(page: Page, username: str, password: str, expected_error: str) -> None:
    login_page = LoginPage(page)

    login_page.navigate()
    login_page.login(username, password)

    expect(login_page.error_message).to_have_text(expected_error)