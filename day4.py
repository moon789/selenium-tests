import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
#url lunch
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
driver.maximize_window()
#autosuggest
driver.find_element(By.ID, "autosuggest").send_keys("ind")
time.sleep(2)
countries=driver.find_elements(By.CSS_SELECTOR,"li[class='ui-menu-item'] a")
print(len(countries))
#Logic behind this( it will search all the letters and will give you the what u wanted. ex: india)
for country in countries:
    if country.text == "India":
        country.click()
        break
time.sleep(1)

#print(driver.find_element(By.ID, "autosuggest").text)
assert driver.find_element(By.ID, "autosuggest").get_attribute("value") == "India"

