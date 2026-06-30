import time
import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

def getweb(url):
    res = requests.get(url, headers=headers)
    return BeautifulSoup(res.text, "html.parser")

def scarpeauthor(authorurl):
    data = getweb(authorurl)
    try:
        return {
            "borndate": data.select_one(".author-born-date").text.strip(),
            "bornlocation": data.select_one(".author-born-location").text.strip(),
            "description": data.select_one(".author-description").text.strip()[100]
        }
    except requests.exceptions.RequestException as e:
        print("Request Failed",e)
    except AttributeError:
        print("Attribute not found.")#most common error
    except Exception as e:
        print("Unknown error",e)

    finally:
        print("Code executed")