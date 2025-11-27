import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
#url lunch
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

name="rahul"
driver.find_element(By.CSS_SELECTOR,"input[id='name']").send_keys("rahul")
driver.find_element(By.ID,"alertbtn").click()
time.sleep(2)
alert = driver.switch_to.alert
alert_Text =alert.text
print(alert_Text)
assert name in alert_Text #it will show rahul name is present in the alert
alert.accept()
