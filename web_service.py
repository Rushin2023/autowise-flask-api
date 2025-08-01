
from flask import Flask, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

@app.route("/")
def home():
    return "AutoWise SA WebuyCars Scraper API is Live!"

@app.route("/scrape")
def scrape_webuycars():
    url = "https://www.webuycars.co.za/buy-a-car"
    headers = {"User-Agent": "Mozilla/5.0"}
    listings = []

    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            for card in soup.select("div.card-body")[:10]:
                title = card.find("h2")
                price = card.find("div", class_="price")
                link = card.find("a", href=True)
                if title and price and link:
                    listings.append({
                        "title": title.text.strip(),
                        "price": price.text.strip(),
                        "link": f"https://www.webuycars.co.za{link['href']}"
                    })
    except Exception as e:
        listings.append({"error": str(e)})

    return jsonify(listings)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
