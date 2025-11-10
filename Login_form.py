from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

# Optional: Prevent browser notifications and logs
chrome_options = Options()
chrome_options.add_argument("--disable-notifications")
chrome_options.add_experimental_option("excludeSwitches", ["enable-logging"])

# Initialize Chrome WebDriver
service = Service()  # You can pass path to chromedriver if not in PATH
driver = webdriver.Chrome(service=service, options=chrome_options)
gitg
try:
    # Step 1: Open the URL
    driver.get("https://www.mysuperhumanrace-uat.com/manage-team")
    driver.maximize_window()
    time.sleep(2)  # Let page load

    # Step 2: Enter email
    email_field = driver.find_element(By.XPATH, "//input[@placeholder='Email Address or Phone Number']")
    email_field.send_keys("testing@mysuperhumanrace.com")

    # Step 3: Enter password
    password_field = driver.find_element(By.XPATH, "//input[@placeholder='Password']")
    password_field.send_keys("test@123")

    # Step 4: Click login button
    login_button = driver.find_element(By.XPATH, "//input[@name='loginBtn']")
    login_button.click()

    # Wait for a few seconds to observe result
    time.sleep(5)

finally:
    # Step 5: Close browser
    driver.quit()
