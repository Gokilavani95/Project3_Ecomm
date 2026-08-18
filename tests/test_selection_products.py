import config
from Pages.login_page import LoginPage
from Pages.product_detail import ProductsPage


def test_random_product_selection_and_cart(driver):
    # Test-Case-5: Scenario: Random selection of products and data extraction
    # Test-Case-6: Scenario: Add selected products to cart and validate
    login_page = LoginPage(driver)

    login_page.enter_username(
        config.USERNAME
    )
    login_page.enter_password(
        config.PASSWORD
    )
    login_page.click_login()

    products_page = ProductsPage(driver)

    selected_products = products_page.select_random_products(4)

    print("\nSelected Products:")

    for product in selected_products:
        print(
            product["name"],
            product["price"]
        )

    assert len(selected_products) == 4
    cart_count = products_page.get_cart_count()

    #screenshot
    # driver.save_screenshot("edge_browser_reports/screenshots/TC#5_TC#6.png")
    driver.save_screenshot("firefox_browser_reports/screenshots/TC#5_TC#6.png")
    print("cart count: ",cart_count)
    assert cart_count == 4

