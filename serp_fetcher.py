import requests
from config import SERP_API_KEY


def get_ai_overview_urls(keyword):

    url = "https://serpapi.com/search"

    params = {
        "engine": "google",
        "q": keyword,
        "api_key": SERP_API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    urls = []

    if "ai_overview" in data:
        sources = data["ai_overview"].get("sources", [])

        for source in sources:
            urls.append(source["link"])

    return urls