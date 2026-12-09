import pytest
from playwright.sync_api import Page, expect
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage

# TC_005 to TC_010
@pytest.mark.parametrize(
    "product_name, product_id",
    [
        ("Sauce Labs Backpack", "sauce-labs-backpack"),
        ("Sauce Labs Bolt T-Shirt", "sauce-labs-bolt-t-shirt"),
        ("Sauce Labs Bike Light", "sauce-labs-bike-light"),
        ("Sauce Labs Fleece Jacket", "sauce-labs-fleece-jacket"),
        ("Sauce Labs Onesie", "sauce-labs-onesie"),
        ("Test.allTheThings() T-Shirt (Red)", "test.allthethings()-t-shirt-(red)"),
    ],
)
def test_add_and_remove_product_from_cart(logged_in_page: Page, product_name: str, product_id: str) -> None:
    inventory_page = InventoryPage(logged_in_page)
    cart_page = CartPage(logged_in_page)

    expect(inventory_page.product_names).to_have_count(6)
    expect(inventory_page.get_product_by_name(product_name)).to_be_visible()

    inventory_page.add_product_to_cart(product_id)

    expect(inventory_page.cart_badge).to_have_text("1")

    inventory_page.open_cart()

    expect(cart_page.get_product_by_name(product_name)).to_be_visible()

    cart_page.remove_product(product_id)

    expect(cart_page.cart_badge).to_be_hidden()