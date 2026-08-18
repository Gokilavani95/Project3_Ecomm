from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):

        self.driver = driver

        self.wait = WebDriverWait(driver, 10)

        self.username = (By.ID, "user-name")
        self.password = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

        self.products_title = (
            By.CLASS_NAME,
            "title"
        )

        self.error_message = (
            By.CSS_SELECTOR,
            "h3[data-test='error']"
        )

        self.menu = (
            By.ID,
            "react-burger-menu-btn"
        )

        self.logout = (
            By.ID,
            "logout_sidebar_link"
        )

    def enter_username(self, username):

        element = self.wait.until(
            EC.visibility_of_element_located(
                self.username
            )
        )

        element.clear()
        element.send_keys(username)

    def enter_password(self, password):

        element = self.wait.until(
            EC.visibility_of_element_located(
                self.password
            )
        )

        element.clear()
        element.send_keys(password)

    def click_login(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.login_button
            )
        ).click()

    def verify_successful_login(self):

        element = self.wait.until(
            EC.visibility_of_element_located(
                self.products_title
            )
        )

        return element.text

    def get_error_message(self):

        element = self.wait.until(
            EC.visibility_of_element_located(
                self.error_message
            )
        )

        return element.text

    def click_menu(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.menu
            )
        ).click()


    def click_logout(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.logout
            )
        ).click()

