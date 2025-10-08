
import requests
from bs4 import BeautifulSoup
import pandas as pd


url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/datasets/Programming_Languages.html"

print("=== Début du scraping ===")


response = requests.get(url)
if response.status_code != 200:
    print("Erreur lors du téléchargement :", response.status_code)
    exit()


soup = BeautifulSoup(response.text, "html.parser")


table = soup.find("table")
rows = table.find_all("tr")


data = []
for i, row in enumerate(rows):
    cols = row.find_all(["td", "th"])
    if len(cols) >= 2:
        lang = cols[0].get_text(strip=True)
        salary = cols[1].get_text(strip=True)

       
        if i == 0 and ("Language" in lang or "Salary" in salary):
            continue

        data.append({"Language": lang, "Average annual salary": salary})


df = pd.DataFrame(data)


output_file = "popular-languages.csv"
df.to_csv(output_file, index=False, encoding="utf-8")

print(" Fichier sauvegardé :", output_file)
print("Aperçu :")
print(df.head())
