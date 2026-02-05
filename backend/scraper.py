import requests
from bs4 import BeautifulSoup

def scrape_wikipedia(url: str):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers, timeout=10)
    if response.status_code != 200:
        raise Exception("Failed to fetch Wikipedia page")

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.find("h1").text.strip()

    paragraphs = soup.find_all("p")
    summary = " ".join(p.text for p in paragraphs[:3]).strip()

    sections = [
        h.text.replace("[edit]", "").strip()
        for h in soup.find_all("h2")
    ][:5]

    return {
        "url": url,
        "title": title,
        "summary": summary,
        "sections": sections,
        "key_entities": {
            "people": [],
            "organizations": [],
            "locations": []
        }
    }
