import time
from selenium.webdriver.support import expected_conditions as EC


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
driver.get("https://in.bookmyshow.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)
mumbai = wait.until(EC.element_to_be_clickable((By.XPATH, "//img[@alt='Mumbai']")))
mumbai.click()
time.sleep(1)

movies= wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/explore/movies-mumbai?cat=MT']")))
movies.click()
time.sleep(1)

geners = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[@class='sc-133848s-2 sc-1y4pbdw-8 ccqrhI dksMXb']")))
geners.click()
time.sleep(5)

horror = wait.until(EC.visibility_of_element_located((By.XPATH, "(//div[@class='sc-133848s-2 sc-1y4pbdw-12 ccqrhI HHDlg'])[20]")))
try:
    horror.click()
    time.sleep(2)
    url =driver.current_url()
    print(url)

except:
    print("Horror was not found.")
time.sleep(5)

#driver.execute_script("window.scrollBy(0, 400);")  # down 500 px
#time.sleep(5)

movies_elements = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//a[contains(@class,'uPavs')]")))

for link in movies_elements:
    img = link.find_element(By.TAG_NAME, "img")
    movie_name = img.get_attribute("alt")
    print(movie_name)

driver.quit()