#!/usr/bin/env python3
"""
China News Fetcher using World News API
"""

import requests
import json
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()


class ChinaNewsFetcher:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("WORLD_NEWS_API_KEY")
        self.base_url = "https://api.worldnewsapi.com"
        self.headers = {"x-api-key": self.api_key, "Content-Type": "application/json"}

    def search_china_news(
        self, text=None, language="en", sort="published-desc", limit=10
    ):
        """
        Search for China news using World News API

        Parameters:
        - text: Search query (optional)
        - language: Language code (default: 'en')
        - sort: Sort order (default: 'published-desc')
        - limit: Number of results (default: 10)
        """
        endpoint = f"{self.base_url}/search-news"

        params = {
            "text": text or "China",
            "language": language,
            "sort": sort,
            "number": limit,
            "country": "china",
        }

        try:
            response = requests.get(endpoint, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching news: {e}")
            return None

    def get_news_by_date(self, date=None, language="en", limit=10):
        """
        Get China news for a specific date

        Parameters:
        - date: Date in YYYY-MM-DD format (default: today)
        - language: Language code (default: 'en')
        - limit: Number of results (default: 10)
        """
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")

        endpoint = f"{self.base_url}/search-news"

        params = {
            "text": "China",
            "language": language,
            "sort": "published-desc",
            "number": limit,
            "country": "china",
            "earliest-publish-date": date,
            "latest-publish-date": date,
        }

        try:
            response = requests.get(endpoint, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching news by date: {e}")
            return None

    def format_news_articles(self, data):
        """Format news articles for display"""
        if not data or "news" not in data:
            return "No news articles found."

        articles = []
        for article in data["news"]:
            formatted = {
                "title": article.get("title", "No title"),
                "summary": article.get("text", "No summary available"),
                "published_date": article.get("publish_date", "Unknown date"),
                "source": article.get("source_country", "Unknown source"),
                "url": article.get("url", "#"),
            }
            articles.append(formatted)

        return articles

    def display_news(self, articles):
        """Display formatted news articles"""
        if isinstance(articles, str):
            print(articles)
            return

        print(f"\n=== China News Summary ===")
        print(f"Total articles: {len(articles)}\n")

        for i, article in enumerate(articles, 1):
            print(f"{i}. {article['title']}")
            print(f"   Published: {article['published_date']}")
            print(f"   Source: {article['source']}")
            print(f"   Summary: {article['summary'][:200]}...")
            print(f"   URL: {article['url']}")
            print("-" * 80)


def main():
    # Initialize the news fetcher
    fetcher = ChinaNewsFetcher()

    print("Fetching China news...")

    # Get today's China news
    news_data = fetcher.search_china_news(limit=10)

    if news_data:
        # Format and display the news
        articles = fetcher.format_news_articles(news_data)
        fetcher.display_news(articles)

        # Save to JSON file
        with open("china_news.json", "w", encoding="utf-8") as f:
            json.dump(
                {"fetch_time": datetime.now().isoformat(), "articles": articles},
                f,
                indent=2,
                ensure_ascii=False,
            )
        print(f"\nNews saved to china_news.json")
    else:
        print("Failed to fetch news")


if __name__ == "__main__":
    main()
