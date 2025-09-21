#!/usr/bin/env python3
"""
Simple news fetcher for current events
"""

import requests
import json
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

def get_current_news():
    """Get current news from various sources"""

    # Try to get news from a free API
    try:
        # NewsAPI example (you'll need to add your own API key)
        api_key = os.getenv("NEWS_API_KEY")  # Replace with actual API key
        url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={api_key}"

        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data.get("articles", [])
        else:
            print(f"API returned status code: {response.status_code}")
            return []
    except Exception as e:
        print(f"Error fetching news: {e}")
        return []

def display_news(articles):
    """Display news articles"""
    if not articles:
        print("No news articles found.")
        return

    print(f"\n=== Today's Top News ({datetime.now().strftime('%Y-%m-%d')}) ===\n")

    for i, article in enumerate(articles[:5], 1):  # Show top 5 articles
        print(f"{i}. {article.get('title', 'No title')}")
        print(f"   Source: {article.get('source', {}).get('name', 'Unknown source')}")
        print(f"   Published: {article.get('publishedAt', 'Unknown date')[:10]}")
        print(f"   Description: {article.get('description', 'No description available')[:150]}...")
        if article.get('url'):
            print(f"   URL: {article['url']}")
        print("-" * 80)

if __name__ == "__main__":
    print("Fetching today's top news...")
    articles = get_current_news()
    display_news(articles)