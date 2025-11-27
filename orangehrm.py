import time
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

username = wait.until(EC.visibility_of_element_located((By.NAME, "username")))
username.send_keys("Admin")

password = wait.until(EC.visibility_of_element_located((By.NAME, "password")))
password.send_keys("admin123")

enter = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
enter.click()
time.sleep(5)


