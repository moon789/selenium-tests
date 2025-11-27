import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
#url lunch
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

'''box=driver.find_element(By.ID, "FirstName")
print(box.is_displayed())
print(box.is_enabled())
driver.close()

box= driver.find_element(By.XPATH, "//input[@value='radio2']")
box.click()
time.sleep(2)
print(box.is_selected()) '''

element = driver.find_element(By.ID, "mousehover")
driver.execute_script("arguments[0].scrollIntoView();", element)




