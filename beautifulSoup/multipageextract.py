import time
import requests
from bs4 import BeautifulSoup
baseurl = "https://quotes.toscrape.com"
headers = {"User-Agent":  "Mozilla/5.0"}

def makesoup(url):
    res = requests.get(url, headers=headers)
    return BeautifulSoup(res.text,"html.parser")

def main():
    allquotes = []
    for pagenum in range(1,11):
        url = (f"{baseurl}/page/{pagenum}/")
        soup = makesoup(url)
        quotes = soup.select(".quote")


        for i in quotes:
            thing = {
            "quote": i.select_one(".text").text.strip(),
            "author": i.select_one(".author").text.strip()
            }
            allquotes.append(thing)
        time.sleep(5)
    return allquotes

print(main())