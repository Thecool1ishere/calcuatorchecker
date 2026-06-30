import requests
from bs4 import BeautifulSoup
import time
import random

url = "https://www.iana.org/help/example-domains"
response = requests.get(url,verify=False)

soup = BeautifulSoup(response.content, "html.parser")
for h1 in soup.find_all("h1"):
        print(h1.text)
for id in soup.find_all(id="footer"):
        print(id.text)
for clasd in soup.find_all(class_="navigation"):
        print(clasd.text)

delay = random.uniform(1,6)

time.sleep(delay)
print("Failed")