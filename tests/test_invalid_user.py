from Pages.login_page import LoginPage
import os

#Test Case-2: Scenario: Login with invalid credentials
def test_invalid_user(driver):
    # Create screenshot folder
    #os.makedirs("edge_browser_reports/screenshots", exist_ok=True)
    os.makedirs("firefox_browser_reports/screenshots", exist_ok=True)

    login = LoginPage(driver)
    username = "Testusr"
    password = "pswd1234"

    login.enter_username(username)
    login.enter_password(password)
    login.click_login()
    error_message = login.get_error_message()
    print("Error message of invalid user: ",error_message)

    # Take screenshot after error message appears
    #driver.save_screenshot("edge_browser_reports/screenshots/invalid_user_TC#2.png")
    driver.save_screenshot("firefox_browser_reports/screenshots/invalid_user_TC#2.png")