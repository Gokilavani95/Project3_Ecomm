class KeywordExecutor:

    def __init__(self, driver, login_page):

        self.driver = driver
        self.login_page = login_page

    def execute(self, keyword, value=None):

        if keyword == "OPEN_URL":

            self.driver.get(value)

        elif keyword == "ENTER_USERNAME":

            self.login_page.enter_username(value)

        elif keyword == "ENTER_PASSWORD":

            self.login_page.enter_password(value)

        elif keyword == "CLICK_LOGIN":

            self.login_page.click_login()

        elif keyword == "VERIFY_LOGIN":

            if value == "success":

                title = self.login_page.verify_successful_login()

                assert title == "Products", \
                    f"Expected Products page, but got: {title}"

            elif value == "locked":

                message = self.login_page.get_error_message()

                assert "locked out" in message.lower(), \
                    f"Unexpected error message: {message}"

            elif value == "invalid":

                message = self.login_page.get_error_message()

                assert (
                    "username and password do not match"
                    in message.lower()
                ), f"Unexpected error message: {message}"

            else:

                raise ValueError(
                    f"Unknown expected result: {value}"
                )

        else:

            raise ValueError(
                f"Unknown keyword: {keyword}"
            )