import pytest
from playwright.sync_api import Page, Playwright
from config import BASE_URL, STANDARD_USER, PASSWORD
from pages.login_page import LoginPage

# Overrides the built-in pytest-playwright fixture to provide the base URL from config.py
@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL

# Runs once per test session and sets 'data-test' as the default attribute for get_by_test_id()
@pytest.fixture(scope="session", autouse=True)
def configure_test_id(playwright: Playwright) -> None:
    playwright.selectors.set_test_id_attribute("data-test")

# Navigates to the home page and logs in the standard user before tests requiring an authenticated session
@pytest.fixture
def logged_in_page(page: Page) -> Page:
    login_page = LoginPage(page)

    login_page.navigate()
    login_page.login(STANDARD_USER, PASSWORD)

    return page