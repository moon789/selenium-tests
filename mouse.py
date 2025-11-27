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
'''
driver.find_element(By.XPATH, "//input[@placeholder='First Name']").send_keys("test@gmail.com")
driver.find_element(By.XPATH, "//input[@placeholder='Last Name']").send_keys("test")
time.sleep(3)

driver.find_element(By.XPATH, "//textarea[@rows='3']").send_keys("Ambika dham")
time.sleep(3)

driver.find_element(By.XPATH, "//input[@ng-model='EmailAdress']").send_keys("test@gmail.com")
time.sleep(3)

driver.find_element(By.XPATH, "//input[@ng-model='Phone']").send_keys("977626292678")
time.sleep(3)

female = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@type='radio' and @value='FeMale']")))
female.click()
time.sleep(3)

# List of hobbies you want to select
hobbies_to_select = ["Cricket", "Movies"]

for hobby in hobbies_to_select:
    checkbox = wait.until(EC.element_to_be_clickable((By.XPATH, f"//input[@type='checkbox' and @value='{hobby}']")))
    checkbox.click()



skills_dropdown = driver.find_element(By.XPATH, "//select[@ng-model='Skill']")
select = Select(skills_dropdown)
select.select_by_visible_text("Python")
time.sleep(3)
 
driver.execute_script("window.scrollBy(0, 500);")

country_dropdown = driver.find_element(By.XPATH, "//span[@role='combobox']")
country_dropdown.click()
country_dropdown.send_keys("india")

time.sleep(3) '''

interactions= driver.find_element(By.XPATH, "//a[text()='Interactions ']")
drag= driver.find_element(By.XPATH, "//a[text()='Drag and Drop ']")
static= driver.find_element(By.XPATH, "//a[text()='Static ']")

#mouse hover action:
#Need to create action chain class.
#Create object of the class

act=ActionChains(driver)
act.move_to_element(interactions).move_to_element(drag).move_to_element(static).click().perform()

time.sleep(3)
print(driver.current_url)