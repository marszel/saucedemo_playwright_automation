from playwright.sync_api import Locator, Page

class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        # Product list & sorting
        self.product_names = page.get_by_test_id("inventory-item-name")
        self.product_prices = page.get_by_test_id("inventory-item-price")
        self.sort_dropdown = page.get_by_test_id("product-sort-container")

        # Cart header elements
        self.cart_link = page.get_by_test_id("shopping-cart-link")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")

        # Sidebar menu
        self.burger_menu_btn = page.locator("#react-burger-menu-btn")
        self.logout_link = page.get_by_test_id("logout-sidebar-link")
        self.reset_sidebar_link = page.get_by_test_id("reset-sidebar-link")

        # Product details view
        self.details_name = page.get_by_test_id("inventory-item-name")
        self.details_desc = page.get_by_test_id("inventory-item-desc")
        self.details_price = page.get_by_test_id("inventory-item-price")
        self.details_img = page.locator(".inventory_details_img")
        self.back_to_products_btn = page.get_by_test_id("back-to-products")

    def get_product_by_name(self, product_name: str) -> Locator:
        return self.product_names.filter(has_text=product_name)

    def get_add_to_cart_button(self, product_id: str) -> Locator:
        return self.page.get_by_test_id(f"add-to-cart-{product_id}")

    def add_product_to_cart(self, product_id: str) -> None:
        self.get_add_to_cart_button(product_id).click()

    def open_cart(self) -> None:
        self.cart_link.click()

    def sort_products(self, option: str) -> None:
        self.sort_dropdown.select_option(option)

    def get_all_product_names(self) -> list[str]:
        return self.product_names.all_text_contents()

    def get_all_product_prices(self) -> list[float]:
        raw_prices = self.product_prices.all_text_contents()
        return [float(price.replace("$", "")) for price in raw_prices]

    def open_first_product_details(self) -> str:
        first_product = self.product_names.first
        name = first_product.text_content() or ""
        first_product.click()
        return name

    def back_to_products(self) -> None:
        self.back_to_products_btn.click()

    def logout(self) -> None:
        self.burger_menu_btn.click()
        self.logout_link.click()

    def reset_app_state(self) -> None:
        self.burger_menu_btn.click()
        self.reset_sidebar_link.click()