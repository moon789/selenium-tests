import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
#url lunch
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()


'''checkboxes = driver.find_elements(By.XPATH,"//input[@type='checkbox']")
print(len(checkboxes))

for checkbox in checkboxes:
    if checkbox.get_attribute("value") == "option2":
        checkbox.click()
        assert checkbox.is_selected()
        break

time.sleep(2) 

#radio button.

moon = driver.find_element(By.XPATH, "//input[@value='radio1']")  # find element
moon.click()  # click it 

#throught css selector
radio= driver.find_element(By.CSS_SELECTOR,"input[value='radio3']")
radio.click()
assert radio.is_selected()
time.sleep(2)

 #Locate the textbox and check if it is displayed
assert driver.find_element(By.ID, "displayed-text").is_displayed()

# Click the button to hide the textbox
driver.find_element(By.ID, "hide-textbox").click()
time.sleep(2)
# Assert that the textbox is no longer displayed
assert not driver.find_element(By.ID, "displayed-text").is_displayed() '''







