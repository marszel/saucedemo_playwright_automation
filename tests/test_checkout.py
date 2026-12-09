from playwright.sync_api import Page, expect
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage

# TC_016
def test_verify_complete_purchase_flow_for_multiple_items(logged_in_page: Page) -> None:
    inventory_page = InventoryPage(logged_in_page)
    cart_page = CartPage(logged_in_page)
    checkout_page = CheckoutPage(logged_in_page)

    inventory_page.add_product_to_cart("sauce-labs-backpack")
    inventory_page.add_product_to_cart("sauce-labs-bike-light")
    inventory_page.open_cart()

    expect(cart_page.cart_badge).to_have_text("2")

    cart_page.proceed_to_checkout()

    expect(logged_in_page).to_have_url("/checkout-step-one.html")

    checkout_page.fill_customer_info("Katarzyna", "Kowalska", "12-345")

    expect(logged_in_page).to_have_url("/checkout-step-two.html")
    expect(checkout_page.item_names).to_have_text(["Sauce Labs Backpack", "Sauce Labs Bike Light"])
    expect(checkout_page.payment_info_value).to_have_text("SauceCard #31337")
    expect(checkout_page.shipping_info_value).to_have_text("Free Pony Express Delivery!")
    expect(checkout_page.subtotal_label).to_have_text("Item total: $39.98")

    checkout_page.finish_order()

    expect(logged_in_page).to_have_url("/checkout-complete.html")
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")
    expect(checkout_page.cart_badge).to_be_hidden()