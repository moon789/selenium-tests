import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
driver.implicitly_wait(5)
driver.maximize_window()
driver.find_element(By.CSS_SELECTOR, ".search-keyword").send_keys("ber")
time.sleep(2)
products  = driver.find_elements(By.XPATH, "//div[@class='products']/div")
count= len(products )
assert count > 0
for product in products :
    product.find_element(By.XPATH, "div/button").click()

driver.find_element(By.CSS_SELECTOR, "img[alt='Cart']").click()
driver.find_element(By.CSS_SELECTOR,"button[type='button']").click()
time.sleep(2)
driver.find_element(By.XPATH,"//input[@type='text']").send_keys("rahul")
driver.find_element(By.CSS_SELECTOR,"button[class='promoBtn']").click()



