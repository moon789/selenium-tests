from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 1️⃣ Open browser and navigate
driver = webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Windows.html")

# 2️⃣ Wait until the link "Open Seperate Multiple Windows" is clickable and click it
wait = WebDriverWait(driver, 10)  # max wait 10 seconds
link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Open Seperate Multiple Windows")))
link.click()

# 3️⃣ Wait until the button to open multiple windows is clickable and click it
button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@onclick='multiwindow()']")))
button.click()

# 4️⃣ Get all window handles
windowIDs = driver.window_handles
parentwindow = windowIDs[0]

print("All window handles:", windowIDs)

# 5️⃣ Loop through all windows
for win in windowIDs:
    driver.switch_to.window(win)
    print("Current window title:", driver.title)

    # Close Selenium homepage if found
    if driver.title == "Selenium":
        print("Closing Selenium window...")
        driver.close()

# 6️⃣ Switch back to parent window
driver.switch_to.window(parentwindow)
print("Back to parent window:", driver.title)

# ✅ Done, you can continue further automation here
