import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
res = requests.get(url)
soup = BeautifulSoup(res.text, "html.parser")

title = soup.select_one(".product_main h1").text
price = soup.select_one(".price_color").text

print("📘 Title:", title)
print("💰 Price:", price.encode('latin1').decode('utf-8'))

