import requests
from bs4 import BeautifulSoup
import time

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/115.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive"
}


url = "https://www.amazon.com/s?k=iphone+16&crid=2TUPFH9OHZITS&sprefix=iphone+16%2Caps%2C157&ref=nb_sb_noss_1"
var=requests.get(url,headers=headers)
#print(var.status_code)
soup = BeautifulSoup(var.text, "html.parser")
quotefinder = soup.find_all(class_ = "a-price")
time.sleep(10)
#print(quotefinder)
for quote in quotefinder: 
        text = quote.find(class_ = "a-price-whole").text
#       author = quote.find(class_ = "author").text
        time.sleep(10) 
        print(f"Price : {text}")
#       print(f"Author : {author}")