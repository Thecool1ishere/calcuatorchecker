from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.get("https://www.amazon.com/s?k=funhang+ebm1&crid=2K42S5GXVWOGB&sprefix=funhang%2Caps%2C220&ref=nb_sb_ss_p13n-expert-pd-ops-ranker_4_7")

heading = driver.find_element(By.XPATH, "//input[@type='text']")


print(heading.get_attribute("value"))