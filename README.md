# SauceDemo Automation Testing using Python

## Project Overview

This project automates the testing of the SauceDemo web application using Python and Selenium WebDriver.

The automation scripts cover user login and the complete customer purchase workflow, from logging in to completing checkout and logging out.

Test data is maintained in Excel files and loaded dynamically using the OpenPyXL library. Pytest is used to execute test cases with parameterized input data.

## Technologies Used

- **Python** – Programming language
- **Selenium WebDriver** – Browser automation
- **Pytest** – Test execution and parameterization
- **OpenPyXL** – Reading test data from Excel files
- **Microsoft Excel** – Test data management
- **Microsoft Edge** – Browser used for automation

## Project Structure

```text
saucedemo-automation-testing/
│
├── saucedemo.py
├── loginpage.xlsx
└── information.xlsx
```

## Test Data Management

The project uses two Excel files:

### 1. loginpage.xlsx
Contains:
- Username
- Password

The login data is read using OpenPyXL and passed to the login test using Pytest parameterization.

### 2. information.xlsx
Contains:
- First Name
- Last Name
- Postal Code

This data is used to fill in the customer information during checkout.

## Test Scenarios

### Test Case 1: Login Testing

- Launch Microsoft Edge browser.
- Navigate to the SauceDemo application.
- Enter username and password from Excel.
- Click the login button.
- Verify successful login by checking the current URL.
- Close the browser after execution.

### Test Case 2: Customer Purchase Workflow

- Launch the browser and open SauceDemo.
- Log in using Excel test data.
- Add Sauce Labs Backpack to the cart.
- Open the shopping cart.
- Proceed to checkout.
- Enter customer information from Excel.
- Continue and finish the checkout.
- Return to the products page.
- Log out of the application.
- Close the browser.

## Key Automation Concepts Implemented

- Selenium WebDriver browser automation
- Locating elements using ID and Class Name
- Explicit waits using WebDriverWait
- Expected Conditions for clickable elements
- Reading test data from Excel using OpenPyXL
- Pytest parameterization
- Reusable methods for different application actions
- Assertions for login validation
- Browser cleanup using `try-finally`

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/SANTHIYA1304/saucedemo-automation-testing.git
```

### 2. Navigate to the Project Folder

```bash
cd saucedemo-automation-testing
```

### 3. Install Required Libraries

```bash
pip install selenium pytest openpyxl
```

### 4. Run the Automation Tests

```bash
pytest -v -s saucedemo.py
```

## Learning Outcomes

- Gained practical experience in Selenium automation using Python.
- Learned to read and manage test data using Excel.
- Practiced data-driven testing with Pytest parameterization.
- Implemented reusable automation methods.
- Used explicit waits to handle web elements.
- Automated an end-to-end e-commerce checkout workflow.

## Application Under Test

https://www.saucedemo.com/

## Author

**Santhiya**  
Computer Science and Engineering
