import requests
from bs4 import BeautifulSoup

# 1. Liitä tähän oma Discord Webhook -linkkisi
WEBHOOK_URL = "your webhook"

# 2. Tavoitehinta (ensimmäisen kirjan hinta on £51.77, joten tämä hälyttää heti)
TAVOITEHINTA = 55.00

def laheta_discord_viesti(viesti):
    data = {"content": viesti}
    vastaus = requests.post(WEBHOOK_URL, json=data)
    if vastaus.status_code == 204:
        print("Hälytys lähetetty Discordiin!")
    else:
        print(f"Virhe Discord-lähetyksessä: {vastaus.status_code}")

def tarkista_hinta():
    # Haetaan etusivu ja poimitaan sieltä ensimmäisen kirjan sivu automaattisesti
    etusivu_url = "https://books.toscrape.com/"
    etusivu = requests.get(etusivu_url)
    etusivu_soup = BeautifulSoup(etusivu.text, "html.parser")
    
    # Haetaan ensimmäisen kirjan suhteellinen linkki
    eka_kirja_polku = etusivu_soup.find("article", class_="product_pod").h3.a["href"]
    tuote_url = etusivu_url + eka_kirja_polku
    
    # Haetaan varsinainen tuotesivu
    vastaus = requests.get(tuote_url)
    vastaus.encoding = "utf-8"
    soup = BeautifulSoup(vastaus.text, "html.parser")
    
    nimi_elementti = soup.find("h1")
    hinta_elementti = soup.find("p", class_="price_color")
    
    if not nimi_elementti or not hinta_elementti:
        print("Virhe: Sivun rakennetta ei tunnistettu.")
        return

    nimi = nimi_elementti.text
    hinta = float(hinta_elementti.text.replace("£", ""))
    
    print(f"Tarkistettu: {nimi} | Nykyinen hinta: £{hinta}")
    
    if hinta <= TAVOITEHINTA:
        ilmoitus = (
            f"🚨 **HINTA-ALE HAVAITTU!** 🚨\n"
            f"**Tuote:** {nimi}\n"
            f"**Nykyinen hinta:** £{hinta} (Tavoite: £{TAVOITEHINTA})\n"
            f"**Linkki:** {tuote_url}"
        )
        laheta_discord_viesti(ilmoitus)

tarkista_hinta()