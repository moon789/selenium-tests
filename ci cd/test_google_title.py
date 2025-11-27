from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# Setup Chrome driver
options = Options()
options.add_argument("--headless")  # Optional: runs in background
driver = webdriver.Chrome(options=options)

# Open Google
driver.get("https://www.google.com")
print("Title is:", driver.title)

# Search for something
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenium")
search_box.submit()

print("Title after search:", driver.title)

# Close browser
driver.quit()
