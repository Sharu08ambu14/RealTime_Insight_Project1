import requests
import json

with open("config.json") as f:
    config = json.load(f)

NEWSAPI_KEY = config.get("NEWSAPI_KEY")
if not NEWSAPI_KEY:
    raise ValueError("NEWSAPI_KEY is missing in config.json")

def fetch_news(category="business", country="us"):
    url = f"https://newsapi.org/v2/top-headlines?category={category}&country={country}&apiKey={NEWSAPI_KEY}"
    response = requests.get(url)
    if response.status_code != 200:
        print(f"NewsAPI request failed: {response.status_code} {response.text}")
        return []
    data = response.json()
    return data.get("articles", [])
