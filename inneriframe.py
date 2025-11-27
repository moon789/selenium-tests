import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
#url lunch
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()



driver.find_element(By.LINK_TEXT,'OrangeHRM, Inc').click()
time.sleep(4)


