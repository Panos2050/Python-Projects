import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:138.0) Gecko/20100101 Firefox/138.0"
}

url = "https://www.amazon.com/Automate-Boring-Stuff-Python-Programming/dp/1593275994"
response = requests.get(url, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Try to find the price (Amazon uses different IDs/classes often)
price = soup.select_one("span.a-offscreen")

if price:
    print("💰 Price:", price.text)
else:
    print("⚠️ Price not found. Amazon may have blocked or changed layout.")
print(soup.title.text)
