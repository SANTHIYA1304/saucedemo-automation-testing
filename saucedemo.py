from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import openpyxl
import pytest

workbook=openpyxl.load_workbook("loginpage.xlsx")
login_sheet=workbook.active
login_data=[]
for row in range(2,login_sheet.max_row+1):
    username=login_sheet.cell(row,1).value
    password=login_sheet.cell(row,2).value
    login_data.append((username,password))

workbook=openpyxl.load_workbook("information.xlsx")
customer_sheet=workbook.active
customer_data=[]
for row in range(2,customer_sheet.max_row+1):
    firstname=customer_sheet.cell(row,1).value
    lastname=customer_sheet.cell(row,2).value
    postalcode=customer_sheet.cell(row,3).value
    customer_data.append((firstname,lastname,postalcode))

workbook.close()

class test:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(self.driver,3)

    def login(self,username,password):
        self.driver.find_element(By.ID,"user-name").send_keys(username)
        self.driver.find_element(By.ID,"password").send_keys(password)
        time.sleep(1)
        self.wait.until(EC.element_to_be_clickable((By.ID,"login-button"))).click()
        time.sleep(1)
        assert "inventory.html" in self.driver.current_url, "Login failed"
        print("Login successful")
        

    def add_to_cart(self):
        self.wait.until(EC.element_to_be_clickable((By.ID,"add-to-cart-sauce-labs-backpack"))).click()
        time.sleep(1)

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"shopping_cart_link"))).click()
        time.sleep(1)

    def checkout(self):
        self.wait.until(EC.element_to_be_clickable((By.ID,"checkout"))).click()
        time.sleep(1)

    def details(self,firstname,lastname,postalcode):
        self.driver.find_element(By.ID,"first-name").send_keys(firstname)
        self.driver.find_element(By.ID,"last-name").send_keys(lastname)
        self.driver.find_element(By.ID,"postal-code").send_keys(postalcode)
        time.sleep(2)
        self.wait.until(EC.element_to_be_clickable((By.ID,"continue"))).click()

    def finish(self):
        time.sleep(2)
        self.wait.until(EC.element_to_be_clickable((By.NAME,"finish"))).click()
        time.sleep(2)

    def back_to_home(self):
        self.driver.find_element(By.ID,"back-to-products").click()
        time.sleep(1)

    def logout(self):
        self.driver.find_element(By.ID,"react-burger-menu-btn").click()
        time.sleep(1)
        self.driver.find_element(By.ID,"logout_sidebar_link").click()
        time.sleep(1)

@pytest.mark.parametrize("username,password", login_data)
def test_login(username, password):
    driver = webdriver.Edge()
    try:
        driver.maximize_window()
        driver.get("https://www.saucedemo.com")
        t1 = test(driver)
        t1.login(username, password)
        print(f"SUCCESS for {username}")
    finally:
        driver.quit()

@pytest.mark.parametrize(
    "login_info, customer_info",
    list(zip(login_data, customer_data)),
)
def test_customer(login_info, customer_info):
    username, password = login_info
    firstname, lastname, postalcode = customer_info

    driver = webdriver.Edge()
    try:
        driver.maximize_window()
        driver.get("https://www.saucedemo.com")
        t1 = test(driver)
        t1.login(username, password)
        t1.add_to_cart()
        t1.open_cart()
        t1.checkout()
        t1.details(firstname, lastname, str(postalcode))
        t1.finish()
        t1.back_to_home()
        t1.logout()
        print(f"SUCCESS for {username}")
    finally:
        driver.quit()




    
