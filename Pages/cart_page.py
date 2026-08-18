from selenium.webdriver.common.by import By
from Pages.base_page import BasePage


class CartPage(BasePage):

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")

    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")

    def get_cart_products(self):

        items = self.get_elements(self.CART_ITEMS)

        products = []

        for item in items:

            name = item.find_element(
                By.CLASS_NAME,
                "inventory_item_name"
            ).text

            price = item.find_element(
                By.CLASS_NAME,
                "inventory_item_price"
            ).text

            products.append({
                "name": name,
                "price": price
            })

        return products

    def get_cart_item_count(self):
        return len(self.get_elements(self.CART_ITEMS))

    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)