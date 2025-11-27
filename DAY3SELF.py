import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/client/#/auth/login")
driver.maximize_window()
driver.find_element(By.LINK_TEXT,"Forgot password?").click()
#emailaddress
driver.find_element(By.XPATH,"//form/div[1]/input").send_keys("testjio@gmail.com")
#password
driver.find_element(By.XPATH,"//form/div[2]/input").send_keys("EFEF")
driver.find_element(By.XPATH,"//form/div[3]/input").send_keys("EFEF")
driver.find_element(By.XPATH,"//button[@class='btn btn-custom btn-block']").click()

driver.find_element(By.XPATH,"//button[text()='Save New Password']").click()

time.sleep(3)