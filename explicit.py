from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC, expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import time

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.implicitly_wait(2)
driver.maximize_window()

# Search for product and add to cart
driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber")
time.sleep(2)
products = driver.find_elements(By.XPATH, "//div[@class='products']/div")
assert len(products) > 0
for product in products:
    product.find_element(By.XPATH, "div/button").click()

# Proceed to cart
driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()
driver.find_element(By.XPATH, "//button[text()='PROCEED TO CHECKOUT']").click()

#sum validation


# Wait for input box and enter promo code
wait = WebDriverWait(driver, 10)
promo_input = wait.until(expected_conditions.element_to_be_clickable((By.XPATH, "//input[@placeholder='Enter promo code']")))
promo_input.send_keys("rahulshettyacademy")

# Click Apply button
driver.find_element(By.CSS_SELECTOR, ".promoBtn").click()

# ✅ Wait for promo message to become visible
promo_message = wait.until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "promoInfo")))
print("Promo message:", promo_message.text)


