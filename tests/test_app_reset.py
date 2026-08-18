from Pages.login_page import LoginPage
from Pages.product_detail import ProductsPage

import config
import os

def test_reset_app_state(driver):
    #Test-Case-10:  Scenario: Validate "Reset App State" functionality
    login_page = LoginPage(driver)

    login_page.enter_username(
        config.USERNAME
    )

    login_page.enter_password(
        config.PASSWORD
    )

    login_page.click_login()

    # screenshot_dir = os.path.join(
    #     "edge_browser_reports",
    #     "screenshots",
    #     "TC#10")
    screenshot_dir = os.path.join(
        "firefox_browser_reports",
        "screenshots",
        "TC#10")
    os.makedirs(screenshot_dir, exist_ok=True)

    products_page = ProductsPage(driver)

    products_page.select_random_products(4)
    cart_count = products_page.get_cart_count()

    assert  cart_count== 4
    print("Cart count: ",cart_count)
    # screenshot
    screenshot_path = os.path.join(
        screenshot_dir,
        "cart_before_reset.png"
    )
    driver.save_screenshot(screenshot_path)


    products_page.reset_app_state()
    cart_count_after_reset = products_page.get_cart_count()
    assert cart_count_after_reset == 0
    # screenshot
    screenshot_path = os.path.join(
        screenshot_dir,
        "cart_after_reset.png"
    )
    driver.save_screenshot(screenshot_path)
    print("Cart count after reset: ",cart_count_after_reset)
