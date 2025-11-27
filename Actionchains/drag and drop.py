import time

from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://demoqa.com/droppable/")
driver.maximize_window()
driver.implicitly_wait(10)
source = driver.find_element(By.XPATH, "//div[@id='draggable']")
target = driver.find_element(By.XPATH, "//div[@id='simpleDropContainer']//div[@id='droppable']")

time.sleep(4)
actions = ActionChains(driver)
actions.drag_and_drop(source, target).perform()
print(driver.title)
time.sleep(3)