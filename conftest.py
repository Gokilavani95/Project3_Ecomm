import pytest
from selenium import webdriver

import config


# @pytest.fixture
# def driver():
#     if config.BROWSER == "chrome":
#         driver = webdriver.Chrome()
#     elif config.BROWSER=="firefox":
#         driver = webdriver.Firefox()
#     elif config.BROWSER=="ie":
#         driver = webdriver.Ie()
#     else:
#         raise ValueError(f"Unsupported browser: {config.BROWSER}")
#
#     driver.maximize_window()
#     driver.implicitly_wait(10)
#     driver.get(config.BASE_URL)
#     #return driver
#     yield driver
#     driver.quit()
@pytest.fixture
def driver():

    options = webdriver.ChromeOptions()

    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False
        }
    )

    options.add_argument(
        "--disable-features=PasswordLeakDetection"
    )
    browser = config.BROWSER.lower()

    # Browser selection
    if browser == "chrome":
        driver = webdriver.Chrome(options=options)

    elif browser== "firefox":
        driver = webdriver.Firefox()

    elif browser == "edge":
        driver = webdriver.Edge()

    else:
        raise ValueError(
            f"Unsupported browser: {config.BROWSER}"
        )

    driver.maximize_window()

    driver.implicitly_wait(10)

    driver.get(config.BASE_URL)

    yield driver

    driver.quit()