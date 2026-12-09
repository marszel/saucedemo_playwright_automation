import re
import pytest
from playwright.sync_api import Page, expect
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

# TC_004
def test_successful_logout(logged_in_page: Page) -> None:
    inventory_page = InventoryPage(logged_in_page)
    login_page = LoginPage(logged_in_page)

    inventory_page.logout()

    expect(logged_in_page).to_have_url("/")
    expect(login_page.username_input).to_be_visible()

# TC_011 to TC_014
@pytest.mark.parametrize(
    "sort_option, sort_type",
    [
        ("az", "text_asc"),
        ("za", "text_desc"),
        ("lohi", "price_asc"),
        ("hilo", "price_desc"),
    ],
)
def test_dynamic_product_sorting(logged_in_page: Page, sort_option: str, sort_type: str) -> None:
    inventory_page = InventoryPage(logged_in_page)
    expect(inventory_page.product_names.first).to_be_visible()
    initial_count = inventory_page.product_names.count()

    inventory_page.sort_products(sort_option)

    expect(inventory_page.product_names).to_have_count(initial_count)
    if "text" in sort_type:
        displayed_titles = inventory_page.get_all_product_names()
        expected_titles = sorted(displayed_titles, reverse=(sort_type == "text_desc"))
        assert displayed_titles == expected_titles
    elif "price" in sort_type:
        displayed_prices = inventory_page.get_all_product_prices()
        expected_prices = sorted(displayed_prices, reverse=(sort_type == "price_desc"))
        assert displayed_prices == expected_prices

# TC_015
def test_verify_product_details_page_content_and_navigation(logged_in_page: Page) -> None:
    inventory_page = InventoryPage(logged_in_page)
    expect(inventory_page.product_names.first).to_be_visible()

    target_product_name = inventory_page.open_first_product_details()

    expect(logged_in_page).to_have_url(re.compile(r".*/inventory-item\.html"))
    expect(inventory_page.details_name).to_have_text(target_product_name)
    expect(inventory_page.details_desc).to_be_visible()
    expect(inventory_page.details_img).to_be_visible()
    expect(inventory_page.details_price).to_be_visible()

    inventory_page.back_to_products()

    expect(logged_in_page).to_have_url("/inventory.html")

# TC_017
def test_verify_application_state_reset_via_sidebar_panel(logged_in_page: Page) -> None:
    inventory_page = InventoryPage(logged_in_page)
    first_product_id = "sauce-labs-backpack"

    inventory_page.add_product_to_cart(first_product_id)
    expect(inventory_page.cart_badge).to_have_text("1")

    inventory_page.reset_app_state()
    expect(inventory_page.cart_badge).to_be_hidden()

    logged_in_page.reload()

    expect(inventory_page.get_add_to_cart_button(first_product_id)).to_be_visible()