import pytest
import time
import sys
import os

# -----------------------------
# Make sure Python can find PageObjects
# -----------------------------
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from PageObjects.LoginPage import LoginPage
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


class Test_001_Login:
    base_url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
    username = "Admin"
    password = "admin123"

    # -----------------------------
    # Test 1: Verify Login Page Title
    # -----------------------------
    def test_loginPageTitle(self):
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.get(self.base_url)
        time.sleep(3)

        actual_title = driver.title
        expected_title = "OrangeHRM"

        assert actual_title == expected_title, f"Login Page Title is Incorrect. Found: {actual_title}"
        print("Login Page Title Verified Successfully!")

        driver.quit()

    # -----------------------------
    # Test 2: Perform Login
    # -----------------------------
    def test_login(self):
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.get(self.base_url)
        time.sleep(3)

        login_page = LoginPage(driver)
        login_page.setUsername(self.username)
        time.sleep(1)
        login_page.setPassword(self.password)
        time.sleep(1)
        login_page.clickLogin()
        time.sleep(5)  

        home_title = driver.title
        expected_home_title = "OrangeHRM"
        assert home_title == expected_home_title, f"Home Page Title mismatch. Found: {home_title}"
        print("Login Successful and Home Page Title Verified!")

        time.sleep(10)  
        driver.quit()
