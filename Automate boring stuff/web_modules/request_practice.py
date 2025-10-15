import requests

response = requests.get("http://automatetheboringstuff.com/files/rj.txt")
print(response.status_code)