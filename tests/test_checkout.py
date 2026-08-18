import os
import pytest_html

from Pages.login_page import LoginPage
from Pages.product_detail import ProductsPage
from Pages.cart_page import CartPage
from Pages.checkout_page import CheckoutPage
import config


def test_complete_checkout(driver, extras):
    #Test-Case-8:  Scenario: Complete checkout and validate order

    login_page = LoginPage(driver)

    login_page.enter_username(config.USERNAME)
    login_page.enter_password(config.PASSWORD)
    login_page.click_login()

    products_page = ProductsPage(driver)

    selected_products = products_page.select_random_products(4)

    products_page.open_cart()

    cart_page = CartPage(driver)

    assert cart_page.get_cart_products() == selected_products

    cart_page.click_checkout()

    checkout_page = CheckoutPage(driver)

    checkout_page.enter_customer_details(
        "Gokilavani",
        "Prakash",
        "600001"
    )

    checkout_page.click_continue()

    summary = checkout_page.get_summary_items()

    # Create screenshot folder
    # os.makedirs("edge_browser_reports/screenshots", exist_ok=True)
    os.makedirs("firefox_browser_reports/screenshots", exist_ok=True)

    # Save screenshot
    # screenshot_path = os.path.abspath(
    #     "edge_browser_reports/screenshots/TC#8_ordersummary.png"
    # )
    screenshot_path = os.path.abspath(
        "firefox_browser_reports/screenshots/TC#8_ordersummary.png"
    )

    driver.save_screenshot(screenshot_path)

    # Add screenshot to HTML report
    extras.append(
        pytest_html.extras.image(
            "screenshots/TC#8_ordersummary.png",
            name="Order Summary Screenshot"
        )
    )

    # Add comment to HTML report
    extras.append(
        pytest_html.extras.text(
            "Order summary displayed successfully. "
            "Screenshot captured before clicking Finish.",
            name="Comment"
        )
    )

    # Validate summary
    assert summary == selected_products

    checkout_page.click_finish()

    message = checkout_page.get_confirmation_message()

    assert "Thank you for your order" in message
    print("Order Confirmation message : ",message)