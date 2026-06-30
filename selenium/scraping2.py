from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://www.amazon.com/s?k=funhang+ebm1&crid=QD1YTFFW8WYQ&sprefix=%2Caps%2C153&ref=nb_sb_ss_recent_5_0_recent")
wait5 = WebDriverWait(driver,5)
wait5.until(EC.presence_of_element_located((By.CSS_SELECTOR,"div[data-component-type='s-search-result']")))
heading = driver.find_elements(By.CSS_SELECTOR, "div[data-component-type='s-search-result']")
searchResults = []
for i in heading:
    searchResults.append([i.find_element(By.CSS_SELECTOR,"a h2 span").text , i.find_element(By.CSS_SELECTOR,"a").get_attribute("href"), i.find_element(By.CSS_SELECTOR,"span.a-price").text.replace("\n",".")])

print(searchResults)