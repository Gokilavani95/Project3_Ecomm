from selenium.webdriver.common.by import By
from Pages.base_page import BasePage


class CheckoutPage(BasePage):

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")

    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")

    SUMMARY_ITEMS = (By.CLASS_NAME, "cart_item")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def enter_customer_details(
            self,
            first_name,
            last_name,
            postal_code):

        self.enter_text(
            self.FIRST_NAME,
            first_name
        )

        self.enter_text(
            self.LAST_NAME,
            last_name
        )

        self.enter_text(
            self.POSTAL_CODE,
            postal_code
        )

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    def click_finish(self):
        self.click(self.FINISH_BUTTON)

    def get_summary_items(self):
        items = self.get_elements(self.SUMMARY_ITEMS)

        result = []

        for item in items:

            name = item.find_element(
                By.CLASS_NAME,
                "inventory_item_name"
            ).text

            price = item.find_element(
                By.CLASS_NAME,
                "inventory_item_price"
            ).text

            result.append({
                "name": name,
                "price": price
            })

        return result

    def get_confirmation_message(self):
        return self.get_text(self.COMPLETE_HEADER)