import requests
from bs4 import BeautifulSoup
url = "https://quotes.toscrape.com"
var=requests.get(url)
soup = BeautifulSoup(var.text, "html.parser")
quotefinder = soup.find_all(class_ = "quote")
#print(quotefinder)
for quote in quotefinder: 
        text = quote.find(class_ = "text").text
        author = quote.find(class_ = "author").text
        print(f"Quote : {text}")
        print(f"Author : {author}")