import requests
from bs4 import BeautifulSoup
from meilisearch import Client

MEILI_URL = "https://3d-model-meili.fly.dev"
MEILI_KEY = "<your-master-key>"

client = Client(MEILI_URL, MEILI_KEY)
idx = client.index("models")

def scrape_thingiverse():
    r = requests.get("https://www.thingiverse.com/newest")
    soup = BeautifulSoup(r.text, "html.parser")
    for card in soup.select(".ThingCard"):  # adjust selector
        title = card.select_one(".ThingTitle").text
        link  = "https://thingiverse.com" + card["href"]
        idx.add_documents([{
          "id": link,
          "title": title,
          "url": link,
        }])

if __name__ == "__main__":
    scrape_thingiverse()
