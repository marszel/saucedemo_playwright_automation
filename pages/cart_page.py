from playwright.sync_api import Locator, Page

class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.cart_item_names = page.get_by_test_id("inventory-item-name")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")
        self.checkout_button = page.get_by_test_id("checkout")

    def get_product_by_name(self, product_name: str) -> Locator:
        return self.cart_item_names.filter(has_text=product_name)

    def remove_product(self, product_id: str) -> None:
        self.page.get_by_test_id(f"remove-{product_id}").click()

    def proceed_to_checkout(self) -> None:
        self.checkout_button.click()