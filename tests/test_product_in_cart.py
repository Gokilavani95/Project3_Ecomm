from Pages.login_page import LoginPage
from Pages.product_detail import ProductsPage
from Pages.cart_page import CartPage
import config

def test_cart_product_details(driver):
    #Test-Case-7:  Scenario: Validate product details inside the cart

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

    products_page.open_cart()

    cart_page = CartPage(driver)

    cart_products = cart_page.get_cart_products()

    assert len(cart_products) == 4

    assert cart_products == selected_products
    print("Product in cart:")
    #screenshot
    # driver.save_screenshot("edge_browser_reports/screenshots/TC#7.png")
    driver.save_screenshot("firefox_browser_reports/screenshots/TC#7.png")
    for product in cart_products:
        print(product["name"], product["price"])