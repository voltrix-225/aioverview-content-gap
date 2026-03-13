import requests
from bs4 import BeautifulSoup


def scrape_page(url):

    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")

        text = soup.get_text(" ", strip=True)

        return {
            "url": url,
            "text": text,
            "soup": soup
        }

    except Exception as e:
        return {
            "url": url,
            "error": str(e)
        }