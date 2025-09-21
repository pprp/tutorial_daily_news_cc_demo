#!/usr/bin/env python3
"""
Simple News Scraper for getting today's headlines
Uses BeautifulSoup to scrape news websites
"""

import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
import time

class SimpleNewsScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def get_bbc_news(self):
        """Get headlines from BBC News"""
        try:
            url = "https://www.bbc.com/news"
            response = self.session.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            headlines = []
            # Find headline elements
            for item in soup.find_all(['h2', 'h3'], limit=20):
                if item.text.strip():
                    headlines.append({
                        'title': item.text.strip(),
                        'source': 'BBC News',
                        'url': 'https://www.bbc.com' + item.find_parent('a')['href'] if item.find_parent('a') and item.find_parent('a').get('href') else '#',
                        'scraped_at': datetime.now().isoformat()
                    })

            return headlines[:10]  # Return top 10

        except Exception as e:
            print(f"Error scraping BBC: {e}")
            return []

    def get_reuters_news(self):
        """Get headlines from Reuters"""
        try:
            url = "https://www.reuters.com/"
            response = self.session.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            headlines = []
            # Find headline elements
            for item in soup.find_all(['h1', 'h2', 'h3'], limit=20):
                if item.text.strip():
                    parent = item.find_parent('a')
                    url = parent['href'] if parent and parent.get('href') else '#'
                    if url.startswith('/'):
                        url = 'https://www.reuters.com' + url

                    headlines.append({
                        'title': item.text.strip(),
                        'source': 'Reuters',
                        'url': url,
                        'scraped_at': datetime.now().isoformat()
                    })

            return headlines[:10]

        except Exception as e:
            print(f"Error scraping Reuters: {e}")
            return []

    def get_china_daily(self):
        """Get headlines from China Daily"""
        try:
            url = "http://www.chinadaily.com.cn/"
            response = self.session.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            headlines = []
            # Find headline elements
            for item in soup.find_all(['h1', 'h2', 'h3', 'h4'], limit=20):
                if item.text.strip():
                    parent = item.find_parent('a')
                    url = parent['href'] if parent and parent.get('href') else '#'

                    headlines.append({
                        'title': item.text.strip(),
                        'source': 'China Daily',
                        'url': url,
                        'scraped_at': datetime.now().isoformat()
                    })

            return headlines[:10]

        except Exception as e:
            print(f"Error scraping China Daily: {e}")
            return []

    def get_all_news(self):
        """Get news from all sources"""
        print("Scraping news from multiple sources...")

        all_news = []

        # Get news from different sources
        bbc_news = self.get_bbc_news()
        reuters_news = self.get_reuters_news()
        china_daily_news = self.get_china_daily()

        all_news.extend(bbc_news)
        all_news.extend(reuters_news)
        all_news.extend(china_daily_news)

        return all_news

    def display_news(self, headlines):
        """Display news headlines"""
        if not headlines:
            print("No headlines found.")
            return

        print(f"\n=== Today's Top News Headlines ===")
        print(f"Total headlines: {len(headlines)}\n")

        for i, headline in enumerate(headlines, 1):
            print(f"{i}. {headline['title']}")
            print(f"   Source: {headline['source']}")
            print(f"   URL: {headline['url']}")
            print("-" * 80)

    def save_to_json(self, headlines, filename="today_news.json"):
        """Save headlines to JSON file"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump({
                'scraped_at': datetime.now().isoformat(),
                'total_headlines': len(headlines),
                'headlines': headlines
            }, f, indent=2, ensure_ascii=False)
        print(f"News saved to {filename}")

def main():
    scraper = SimpleNewsScraper()

    print("Fetching today's news headlines...")

    # Get all news
    headlines = scraper.get_all_news()

    if headlines:
        # Display news
        scraper.display_news(headlines)

        # Save to JSON
        scraper.save_to_json(headlines)

        print(f"\nSuccessfully fetched {len(headlines)} headlines!")
    else:
        print("Failed to fetch news headlines")

if __name__ == "__main__":
    main()