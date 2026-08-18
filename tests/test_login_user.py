import pytest
import openpyxl
import os

from Pages.login_page import LoginPage
from Utils.Data_driven import ExcelReader
from Utils.keyword_driven import KeywordExecutor


DATA_FILE = "test_data/Data.xlsx"
KEYWORD_FILE = "test_data/Keyword.xlsx"


# ==================================================
# DATA DRIVEN
# ==================================================

reader = ExcelReader(DATA_FILE)

login_data = reader.get_test_data(
    "credentials"
)


# ==================================================
# KEYWORD DRIVEN
# ==================================================

def get_keywords(test_case):

    workbook = openpyxl.load_workbook(
        KEYWORD_FILE,
        data_only=True
    )

    sheet = workbook["Sheet1"]

    keywords = []

    for row in sheet.iter_rows(
        min_row=2,
        values_only=True
    ):

        tc = row[0]
        keyword = row[1]
        locator = row[2]
        value = row[3]

        if tc == test_case:

            keywords.append({
                "keyword": keyword,
                "locator": locator,
                "value": value
            })

    workbook.close()

    return keywords


# ==================================================
# TEST
# ==================================================

@pytest.mark.parametrize(
    "data",
    login_data
)
def test_login(driver, data):

    login_page = LoginPage(driver)

    executor = KeywordExecutor(
        driver,
        login_page
    )

    # ----------------------------------------------
    # Convert Sc_01 -> TC01
    # ----------------------------------------------

    test_id = data["Test_id"]

    test_case = test_id.replace(
        "Sc_",
        "TC"
    )

    print("\n" + "=" * 60)

    print(
        f"Test ID       : {test_id}"
    )

    print(
        f"Test Case     : {test_case}"
    )

    print(
        f"Username      : {data['Username']}"
    )

    print(
        "Password      : ********"
    )

    print("=" * 60)

    # ----------------------------------------------
    # Get keywords
    # ----------------------------------------------

    keywords = get_keywords(
        test_case
    )

    assert keywords, (
        f"No keywords found for {test_case}"
    )

    test_result = "PASSED"

    try:

        # ------------------------------------------
        # Execute keywords
        # ------------------------------------------

        for step in keywords:

            keyword = step["keyword"]

            value = step["value"]

            # --------------------------------------
            # Username from Data.xlsx
            # --------------------------------------

            if keyword == "ENTER_USERNAME":

                value = data["Username"]

            # --------------------------------------
            # Password from Data.xlsx
            # --------------------------------------

            elif keyword == "ENTER_PASSWORD":

                value = data["Password"]


            print(
                f"Executing keyword : {keyword}"
            )

            executor.execute(
                keyword,
                value
            )

        print(
            f"Test Result       : {test_result}"
        )

    except Exception as e:

        test_result = "FAILED"

        print(
            f"Test Result       : {test_result}"
        )

        print(
            f"Error             : {e}"
        )

        raise

    finally:

        # ------------------------------------------
        # Update execution details in Excel
        # ------------------------------------------

        reader.update_test_result(
            sheet_name="credentials",
            test_id=test_id,
            test_result=test_result
        )

    # os.makedirs(
    #     "edge_browser_reports/screenshots/TC#1",
    #     exist_ok=True
    # )

    os.makedirs(
        "firefox_browser_reports/screenshots/TC#1",
        exist_ok=True
    )

    screenshot_name = (
        f"{test_id}_{data['Username']}.png"
    )

    # screenshot_path = os.path.join(
    #     "edge_browser_reports",
    #     "screenshots",
    #     "TC#1",
    #     screenshot_name
    # )

    screenshot_path = os.path.join(
        "firefox_browser_reports",
        "screenshots",
        "TC#1",
        screenshot_name
    )

    driver.save_screenshot(screenshot_path)

    print(
        f"Screenshot saved: {screenshot_path}"
    )