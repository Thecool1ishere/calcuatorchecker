from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5500/toscrap.html")

heading = driver.find_element(By.CSS_SELECTOR, "h1.main")
subheading = driver.find_element(By.CSS_SELECTOR, ".content h2")
head3 = driver.find_element(By.CSS_SELECTOR, "h3")
subheadings = driver.find_elements(By.ID, "rand")
print(heading.text)
print(subheading.text)
print(head3.text)
print(subheadings[0].text)