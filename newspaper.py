import requests
from urllib.parse import quote
from config import api_key

class NewsPaper:
    def __init__(self, name):
        self.name = name
        self.api_key = api_key
        self.articles = []
        self.url = self.build_url(self.name)

    def build_url(self, name, top_headlines=False):
        if not self.api_key:
            raise ValueError("API key is missing. Set NEWS_API_KEY or update config.py.")

        if top_headlines:
            return f"https://newsapi.org/v2/top-headlines?country=us&apiKey={self.api_key}"

        query = quote(name)
        return (
            f"https://newsapi.org/v2/everything?q={query}&sortBy=publishedAt&apiKey={self.api_key}"
            
        )

    def fetch_news(self):
        response = requests.get(self.url)
        response.raise_for_status()
        data = response.json()

        if data.get("status") != "ok":
            raise RuntimeError(f"News API error: {data.get('message', 'unknown error')}")

        self.articles = data.get("articles", [])

    def display_articles(self):
        if not self.articles:
            print("No articles found.")
            return

        for index, article in enumerate(self.articles, start=1):
            title = article.get("title", "No title")
            description = article.get("description", "No description")
            url = article.get("url", "No URL")

            print(f"[{index}] {title}")
            print(f"     {description}")
            print(f"     {url}")
            print("-" * 40)