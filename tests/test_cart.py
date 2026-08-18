import config
from Pages.login_page import LoginPage
from Pages.product_detail import ProductsPage


def test_cart_validation(driver):
    #Test-Case-4:  Scenario: Check cart icon visibility
    login = LoginPage(driver)
    product_detail = ProductsPage(driver)

    #login
    login.enter_username(config.USERNAME)
    login.enter_password(config.PASSWORD)
    login.click_login()

    #cart icon validation
    assert product_detail.is_cart_visible()

    driver.save_screenshot("firefox_browser_reports/screenshots/TC#4.png")
    print("cart icon is displayed")


