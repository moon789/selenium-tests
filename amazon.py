import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 1️⃣ Open Chrome and navigate to Amazon
driver = webdriver.Chrome()
driver.get("https://www.amazon.in")

wait = WebDriverWait(driver, 10)

search_box = wait.until(EC.element_to_be_clickable((By.ID, "twotabsearchtextbox")))
search_box.send_keys("iPhone 14")
search_box.send_keys(Keys.ENTER)


product_img = wait.until(
    EC.element_to_be_clickable((By.XPATH, "(//span[contains(text(), 'Apple iPhone 14')])[2]"))
)
if product_img:
    product_img.click()
else:
    print("Sorry, we couldn't find the product.")

time.sleep(5)
driver.switch_to.window(driver.window_handles[1])
driver.execute_script("window.scrollBy(0, 500);")  # down 500 px

driver.find_element(By.XPATH,"(//input[@id='add-to-cart-button'])[2]").click()
time.sleep(5)







