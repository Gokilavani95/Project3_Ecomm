from Pages.login_page import LoginPage
import config
import os

#Test case:3 - Scenario: Validate logout functionality
def test_logout_validation(driver):

    login_logout = LoginPage(driver)

    #Enter username and password to login
    login_logout.enter_username(config.USERNAME)
    login_logout.enter_password(config.PASSWORD)

    login_logout.click_login()

    #Verify successfull login
    login_logout.verify_successful_login()
    print("Login successful")

    #Create folder for screenshot
    # screenshot_dir = os.path.join(
    #     "edge_browser_reports",
    #     "screenshots",
    #     "TC#3"
    # )
    #
    # os.makedirs(
    #     screenshot_dir,
    #     exist_ok=True
    # )
    screenshot_dir = os.path.join(
        "firefox_browser_reports",
        "screenshots",
        "TC#3"
    )

    os.makedirs(
        screenshot_dir,
        exist_ok=True
    )

    screenshot_path = os.path.join(
        screenshot_dir,
        "homepage.png"
    )
    driver.save_screenshot(screenshot_path)
    #click Menu option
    login_logout.click_menu()

    screenshot_path = os.path.join(
        screenshot_dir,
        "menu.png"
    )

    driver.save_screenshot(screenshot_path)


    #click logout option
    login_logout.click_logout()

    #Logout validation
    expected_url = config.BASE_URL
    assert expected_url in driver.current_url
    print("Logged out successfully")

    #Save the screenshot
    screenshot_path = os.path.join(
        screenshot_dir,
        "logged_out.png"
    )

    driver.save_screenshot(screenshot_path)

