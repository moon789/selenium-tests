import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.devtools.v136.fed_cm import Account
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")
driver.maximize_window()

menu_option = driver.find_element(By.XPATH, "//span[@class='context-menu-one btn btn-neutral']") 
act=ActionChains(driver)
act.context_click(menu_option).perform() #rightlick
time.sleep(1)

