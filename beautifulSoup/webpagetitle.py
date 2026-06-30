from bs4 import BeautifulSoup
import requests
# 1
a = open("htmldoc.html", "r", encoding="utf-8")
soup = BeautifulSoup(a,'html.parser')
# try:
#     title = soup.find('h1').text
#     print(title)
# except AttributeError:
#     print("No title found") 
#2
# for p in soup.select(".price"):
#     print(f"Price: {p.text}")
#3
# try:
#     price = soup.select(".price")
#     if not price:
#         raise ValueError("No Price Found")
#     for i in price:
#         print(f"Prices : {i.text}")
# except requests.exceptions.RequestException as e:
#         print("Request Failed",e)
# except AttributeError:
#         print("Attribute not found.")
# except Exception as e:
#         print("Unknown error",e)
#4
# for i in soup.find_all('div', class_="product card"):
#     print(i.text)
#5
first = soup.select_one('.product')
# print(first.text)
# 6
# link = first.select_one('a')["href"]
# print(link)
#7
# try:
#     btn = first.find('.buy-btn')
# except AttributeError:
#     btn = "not found"
# print(btn)