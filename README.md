# Ecomm Selenium Automation Framework

## Project Overview

This project is a **web automation testing framework** developed using **Python, Selenium WebDriver, Pytest, and Page Object Model (POM)**.

The framework automates the **SauceDemo e-commerce application** and covers functional scenarios such as:

- Login validation
- Invalid/locked user validation
- Logout
- Product selection
- Product sorting
- Add products to cart
- Cart validation
- Checkout
- Application reset validation

The framework also supports **cross-browser testing** using Chrome, Firefox, and Edge.

Test execution results are generated as **HTML reports**, and screenshots can be captured during test execution for both passed and failed scenarios.

---

## Application Under Test

**SauceDemo**

`https://www.saucedemo.com/`

The application is used for demonstrating e-commerce workflows such as authentication, product selection, cart operations, and checkout.

---

## Framework Architecture

The framework follows the **Page Object Model (POM)** design pattern.

Each application page has a separate Python class containing:

- Web element locators
- Page-specific actions
- Reusable methods
- Explicit wait logic where required

The test files contain the test scenarios and use the page classes instead of directly interacting with page elements.

This separation makes the framework:

- Reusable
- Maintainable
- Scalable
- Easier to debug
- Easier to extend with new test cases

---

## 📁 Project Structure

```text
Ecomm/
│
├── .venv/
│
├── Pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   ├── login_page.py
│   └── product_detail.py
│
├── tests/
│   ├── __init__.py
│   ├── test_app_reset.py
│   ├── test_cart.py
│   ├── test_checkout.py
│   ├── test_invalid_user.py
│   ├── test_login_user.py
│   ├── test_logout.py
│   ├── test_product_in_cart.py
│   ├── test_product_sort.py
│   └── test_selection_products.py
│
├── test_data/
│   ├── __init__.py
│   ├── Data.xlsx
│   ├── Keyword.xlsx
│   ├── Data - chrome result.xlsx
│   ├── Data - Edge browser result.xlsx
│   └── Data - Firefox browser result.xlsx
│
├── reports/
│ ├── screenshots/ 
│ ├── TC#1_report.html 
│ ├── TC#2_report.html 
│ ├── TC#3_report.html 
│ ├── TC#4_report.html 
│ ├── TC#5_TC#6_report.html 
│ ├── TC#7_report.html 
│ ├── TC#8_report.html 
│ ├── TC#9_report.html 
│ └── TC#10_report.html
│
├── edge_browser_reports/
│   ├── screenshots/
│   │   ├── TC#1/ 
│   │   ├── TC#2/ 
│   │   ├── TC#3/ 
│   │   ├── TC#4/ 
│   │   ├── TC#5_TC#6/ 
│   │   ├── TC#7/ 
│   │   ├── TC#8/ 
│   │   ├── TC#9/ 
│   │   └── TC#10/ 
│   │ 
│   ├── TC#1_new_report.html 
│   ├── TC#2_report.html 
│   ├── TC#3_report.html 
│   ├── TC#4_report.html 
│   ├── TC#5_TC#6_report.html 
│   ├── TC#7_report.html 
│   ├── TC#8_report.html 
│   ├── TC#9_report.html 
│   └── TC#10_report.html
│
├── firefox_browser_reports/
│   ├── screenshots/ 
│   │   ├── TC#1/ 
│   │   ├── TC#2/ 
│   │   ├── TC#3/ 
│   │   ├── TC#4/ 
│   │   ├── TC#5_TC#6/ 
│   │   ├── TC#7/ 
│   │   ├── TC#8/ 
│   │   ├── TC#9/ 
│   │   └── TC#10/ 
│   │ 
│   ├── TC#1_report.html 
│   ├── TC#2_report.html 
│   ├── TC#3_report.html 
│   ├── TC#4_report.html 
│   ├── TC#5_TC#6_report.html 
│   ├── TC#7_report.html 
│   ├── TC#8_report.html 
│   ├── TC#9_report.html 
│   └── TC#10_report.html
│
├── conftest.py
├── config.py
└── README.md
```

---

## Main Components

### `Pages/`

Contains Page Object Model classes.

#### `login_page.py`

Handles login-related operations:

- Enter username
- Enter password
- Click Login
- Validate login error messages
- Logout-related page interactions

#### `product_detail.py`

Handles product-related operations:

- Select products
- Select random products
- Get cart count
- Product-related validations

#### `cart_page.py`

Handles shopping cart operations:

- Open cart
- Validate products
- Remove products
- Continue shopping

#### `checkout_page.py`

Handles checkout operations:

- Enter customer information
- Continue checkout
- Verify checkout details
- Finish order
- Validate successful order completion

#### `base_page.py`

Contains reusable browser/page-level functionality that can be shared by different page classes.

---

## Test Cases

The `tests/` folder contains individual test scenarios.

| Test File | Purpose |
|---|---|
| `test_login_user.py` | Validate successful login |
| `test_invalid_user.py` | Validate invalid/locked user login |
| `test_logout.py` | Validate logout functionality |
| `test_selection_products.py` | Validate product selection |
| `test_product_sort.py` | Validate product sorting |
| `test_product_in_cart.py` | Validate products added to cart |
| `test_cart.py` | Validate cart functionality |
| `test_checkout.py` | Validate complete checkout flow |
| `test_app_reset.py` | Validate application reset/state functionality |

---

## Cross-Browser Testing

The framework supports execution on:

- Google Chrome
- Mozilla Firefox
- Microsoft Edge

The browser can be selected through the project configuration.

---

## HTML Reporting

The project uses the **pytest-html** plugin to generate execution reports.

The HTML report provides information such as:

- Test case name
- Test result
- Execution duration
- Environment information
- Passed tests
- Failed tests
- Error details

Reports are stored in the project's `reports` or browser-specific report directories.

---

## Screenshot Capture

Screenshots are captured during test execution and stored under browser-specific report folders.

---

## 📑 Test Data

The project contains Excel files under the `test_data/` directory.

Excel files can be used for:

- Login test data
- Test case data
- Keyword-driven execution
- Storing execution results
- Maintaining browser-specific results

The `openpyxl` package can be used to read and write Excel files.
---

## Page Object Model Example

A test case should interact with page objects rather than directly using locators.

This keeps the test case simple while the locators and page actions remain inside the Page Object class.

---

## Synchronization

Selenium waits are used to make test execution more reliable.

Explicit waits are preferred when a specific element state must be verified before performing an action.

---

## Configuration

Common test configuration values are maintained in `config.py`.

Keeping configuration values separate from test scripts makes the framework easier to maintain.

---

---

## Key Features

- ✅ Selenium WebDriver automation
- ✅ Python-based framework
- ✅ Pytest test execution
- ✅ Page Object Model
- ✅ Cross-browser testing
- ✅ Chrome support
- ✅ Firefox support
- ✅ Edge support
- ✅ Reusable page classes
- ✅ Explicit/implicit synchronization
- ✅ Excel-based test data support
- ✅ Keyword-driven data support
- ✅ HTML execution reports
- ✅ Screenshot capture
- ✅ Browser-specific result folders
- ✅ Modular and maintainable framework

---

## Conclusion

**Ecomm Selenium Automation Project**

Automation framework developed using:

**Python + Selenium + Pytest + POM + Cross-Browser Testing + HTML Reporting + Screenshots**
