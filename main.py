# import requests
# response = requests.get("https://quotes.toscrape.com/")
# print(response.status_code)
# print(response.content)

# if response.status_code == 200:
#     print("all good")
# else:
#     print("error")


import requests
from bs4 import BeautifulSoup
response = requests.get("https://books.toscrape.com/")

content_html = response.text

soup = BeautifulSoup(content_html, "html.parser")
title = soup.title.get_text(strip=True)
resultats_nb = soup.strong.get_text(strip=True)
print(f"Il y a {resultats_nb} resultats")

# livres_titres = soup.find_all("h3")
# print(livres_titres)
# titres_propres = [livre.a["title"] for livre in livres_titres]
# for t in titres_propres:
#     print(t)

# books_title_h3 = soup.find_all("h3")
# for h3 in books_title_h3:
#     print(h3.find("a").get("title"))

# prix = soup.find_all("p", class_="price_color")
prix_livres = [p.get_text(strip=True).replace("Â", "").replace("£", "") for p in soup.find_all("p", class_="price_color")]
# print(prix_livres)
prix_livres_float = [float(prix_str) for prix_str in prix_livres]
print(prix_livres_float)
moyenne_prix = sum(prix_livres_float) / len(prix_livres_float)
print(f'La moyenne ds prix est : {moyenne_prix:.2f}')
# nombre_arrondi = round(moyenne_prix, 2)
# print(nombre_arrondi)
# with open("test.html", "w") as file:
#     file.write(response.text)
