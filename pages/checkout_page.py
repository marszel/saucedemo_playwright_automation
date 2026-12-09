from playwright.sync_api import Page

class CheckoutPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        # Step 1: Customer information
        self.first_name_input = page.get_by_test_id("firstName")
        self.last_name_input = page.get_by_test_id("lastName")
        self.postal_code_input = page.get_by_test_id("postalCode")
        self.continue_button = page.get_by_test_id("continue")

        # Step 2: Overview
        self.item_names = page.get_by_test_id("inventory-item-name")
        self.payment_info_value = page.get_by_test_id("payment-info-value")
        self.shipping_info_value = page.get_by_test_id("shipping-info-value")
        self.subtotal_label = page.get_by_test_id("subtotal-label")
        self.finish_button = page.get_by_test_id("finish")

        # Step 3: Complete
        self.complete_header = page.get_by_test_id("complete-header")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()

    def finish_order(self) -> None:
        self.finish_button.click()