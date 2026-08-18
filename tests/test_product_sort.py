import pytest

import config
from Pages.login_page import LoginPage
from Pages.product_detail import ProductsPage
import os

@pytest.mark.parametrize(
    "sort_option,expected_type",
    [
        ("Price (low to high)", "price_asc"),
        ("Price (high to low)", "price_desc"),
        ("Name (A to Z)", "name_asc"),
        ("Name (Z to A)", "name_desc")
    ]
)
def test_product_sorting(
        driver,
        sort_option,
        expected_type):
    #Test-Case-9:  Scenario: Validate sorting functionality on the products page
    login_page = LoginPage(driver)

    login_page.enter_username(
        config.USERNAME
    )

    login_page.enter_password(
        config.PASSWORD
    )

    login_page.click_login()

    products_page = ProductsPage(driver)

    products_page.sort_products(
        sort_option
    )

    products = products_page.get_all_products()

    names = [
        product["name"]
        for product in products
    ]

    prices = [
        float(
            product["price"].replace("$", "")
        )
        for product in products
    ]

    #Screenshot folder
    # screenshot_dir = os.path.join(
    #     "edge_browser_reports",
    #     "screenshots",
    #     "TC#9")
    screenshot_dir = os.path.join(
        "firefox_browser_reports",
        "screenshots",
        "TC#9")

    os.makedirs(screenshot_dir, exist_ok=True)

    if expected_type == "price_asc":
        assert prices == sorted(prices)
        print("Product is sorted based on price low to high")
        for product in products:
                print(product["name"],
                      product["price"])
        #screenshot
        screenshot_path = os.path.join(
            screenshot_dir,
            "low to high.png"
        )
        driver.save_screenshot(screenshot_path)

    elif expected_type == "price_desc":
        assert prices == sorted(
            prices,
            reverse=True
        )
        print("Product is sorted based on price high to low")
        for product in products:
                print(product["name"],
                      product["price"])
                # screenshot
                screenshot_path = os.path.join(
                    screenshot_dir,
                    "high to low.png"
                )
                driver.save_screenshot(screenshot_path)

    elif expected_type == "name_asc":
        assert names == sorted(names)
        print("Product is sorted based on name A to Z")
        for product in products:
                print(product["name"],
                      product["price"])
                # screenshot
                screenshot_path = os.path.join(
                    screenshot_dir,
                    "A to Z.png"
                )
                driver.save_screenshot(screenshot_path)

    elif expected_type == "name_desc":
        assert names == sorted(
            names,
            reverse=True
        )
        print("Product is sorted based on name Z to A")
        for product in products:
                print(product["name"],
                      product["price"])
                # screenshot
                screenshot_path = os.path.join(
                    screenshot_dir,
                    "Z to A.png"
                )
                driver.save_screenshot(screenshot_path)