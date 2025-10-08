import requests
response = requests.get("https://quotes.toscrape.com/")
print(response.status_code)
print(response.content)

if response.status_code == 200:
    print("all good")
else:
    print("error")
