import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.devtools.v136.fed_cm import Account
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Register.html")
driver.maximize_window()

wait = WebDriverWait(driver, 10)
interactions= driver.find_element(By.XPATH, "//a[text()='Interactions ']")
drag= driver.find_element(By.XPATH, "//a[text()='Drag and Drop ']")
static= driver.find_element(By.XPATH, "//a[text()='Static ']")

#mouse hover action:
#Need to create action chain class.
#Create object of the class

#1.Mouse hover
act=ActionChains(driver)
act.move_to_element(interactions).move_to_element(drag).move_to_element(static).click().perform()
time.sleep(1)
print(driver.current_url)

#2 right click
