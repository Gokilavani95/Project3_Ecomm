import random

from selenium.webdriver.common.by import By
from Pages.base_page import BasePage


class ProductsPage(BasePage):

    PAGE_TITLE = (By.CSS_SELECTOR, ".title")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")

    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")
    PRODUCT_ITEMS = (By.CLASS_NAME, "inventory_item")

    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    RESET_LINK = (By.ID, "reset_sidebar_link")

    def is_products_page_displayed(self):
        return self.is_displayed(self.PAGE_TITLE)

    def is_cart_visible(self):
        return self.is_displayed(self.CART_ICON)

    def get_product_names(self):
        elements = self.get_elements(self.PRODUCT_NAMES)
        return [element.text for element in elements]

    def get_product_prices(self):
        elements = self.get_elements(self.PRODUCT_PRICES)
        return [element.text for element in elements]

    def get_all_products(self):
        products = []

        items = self.get_elements(self.PRODUCT_ITEMS)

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

    def select_random_products(self, count=4):

        products = self.get_elements(self.PRODUCT_ITEMS)

        selected = random.sample(products, count)

        selected_products = []

        for product in selected:

            name = product.find_element(
                By.CLASS_NAME,
                "inventory_item_name"
            ).text

            price = product.find_element(
                By.CLASS_NAME,
                "inventory_item_price"
            ).text

            button = product.find_element(
                By.TAG_NAME,
                "button"
            )

            button.click()

            selected_products.append({
                "name": name,
                "price": price
            })

        return selected_products

    def get_cart_count(self):
        if self.is_displayed(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))

        return 0

    def open_cart(self):
        self.click(self.CART_ICON)

    def open_menu(self):
        self.click(self.MENU_BUTTON)

    def logout(self):
        self.open_menu()
        self.click(self.LOGOUT_LINK)

    def reset_app_state(self):
        self.open_menu()
        self.click(self.RESET_LINK)

    def sort_products(self, option):
        self.select_dropdown(
            self.SORT_DROPDOWN,
            option
        )