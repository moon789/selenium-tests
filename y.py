import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
time.sleep(4)

driver.find_element(By.LINK_TEXT,"OrangeHRM, Inc" ).click()
time.sleep(4)

windowsIDs = driver.window_handles

parentwindow = windowsIDs[0]    #B307A7F59AE19B0795BA4ED9BD9C6D5F
childwindow = windowsIDs[1]    #631990F04E31DBDC5ED34ECCFCC76E5E

print(parentwindow, childwindow)

driver.switch_to.window(childwindow)
print("title of the childwindow", driver.title)
driver.switch_to.window(parentwindow)
print("title of the parentwindow", driver.title)   