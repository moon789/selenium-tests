import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service  # Use Edge service, not IE

# Provide path to Edge WebDriver
service_obj = Service("C:\\Users\\mkans\\Documents\\python\\edgedriver_win64\\msedgedriver.exe")

# Use correct parameter name: 'service'
driver = webdriver.Edge(service=service_obj)

# Open Google
driver.get("https://www.facebook.com/")
driver.maximize_window()
print(driver.title)
print(driver.current_url)


# Wait for 3 seconds
time.sleep(3)

# Close the browser (recommended cleanup)
driver.quit()
