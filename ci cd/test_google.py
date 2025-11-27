from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

# Initialize Chrome driver
driver = webdriver.Chrome()  # Make sure chromedriver is in PATH or provide the path

# Open Google
driver.get("https://www.google.com")

# Print page title
print("Title of page is:", driver.title)

# Close the browser
driver.quit()
