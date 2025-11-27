import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()

#NAME
driver.find_element(By.NAME, "name").send_keys("name")
#email
driver.find_element(By.NAME, "email").send_keys("Minati.kan@gmail.com")
#checkbox
driver.find_element(By.ID, "exampleCheck1").click()

#submit
driver.find_element(By.XPATH, "//input[@class='btn btn-success']").click()

#gender
drop= select = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
#select.select_by_visible_text("Female")
select.select_by_index(0)
#select.select_by_value("Female")

#gender
driver.find_element(By.XPATH, "//input[@id='inlineRadio1']").click()
#we can find out by the sort cut also (#id and for css .classname)



time.sleep(3)
