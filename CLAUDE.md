# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview
This project is a daily news summary application that focuses on the top influential news from the US and China. The application will use web search capabilities to gather and summarize news content.

## Development Commands
Since this is a new project, common commands will need to be established based on the chosen technology stack:

## Architecture Considerations
The application will likely need:
1. News source integration (APIs or web scraping)
2. Content summarization capabilities
3. Data storage for news articles and summaries
4. Scheduling functionality for daily updates
5. Web interface or API for accessing summaries

## Key Components to Implement
1. News gathering module for US and China sources
2. Content filtering and ranking system
3. Summarization engine

## External Dependencies
Consider these services for news data:
- News APIs (NewsAPI, GNews, etc.)
- Web scraping libraries (BeautifulSoup, Scrapy)
- Summarization services or libraries

## Available Tools

### China News Fetcher (`china_news_fetcher.py`)
A Python script for fetching China news using World News API.

**Usage:**
```bash
python china_news_fetcher.py
```

**Features:**
- Fetches China news from World News API
- Supports date-specific news retrieval
- Formats and displays news articles
- Saves results to JSON file
- Error handling for API requests

**API Key:** Uses World News API key for authentication

**Dependencies:**
- `requests` library for HTTP requests
- `json` for data handling
- `datetime` for date operations

**Output:**
- Console display of news articles
- JSON file (`china_news.json`) with structured news data

### Simple News Scraper (`simple_news_scraper.py`)
A Python script for scraping news headlines from multiple sources including BBC, Reuters, and China Daily.

**Usage:**
```bash
python simple_news_scraper.py
```

**Features:**
- Scrapes headlines from multiple news sources
- Focuses on China news from China Daily
- Includes global news from BBC and Reuters
- Formats and displays news articles
- Saves results to JSON file
- Error handling for network requests

**Dependencies:**
- `requests` library for HTTP requests
- `beautifulsoup4` for HTML parsing
- `json` for data handling
- `datetime` for timestamp operations

**Output:**
- Console display of news headlines
- JSON file (`today_news.json`) with structured news data

**How to Get Today's News:**
1. Use the Simple News Scraper for current headlines:
   ```bash
   python simple_news_scraper.py
   ```
2. The scraper will fetch and display today's top news stories
3. Results are automatically saved to `today_news.json`

**Sample Output:**
```
=== Today's Top News Headlines ===
Total headlines: 10

1. Open China: China's open market draws global investment
   Source: China Daily
   URL: [link]
--------------------------------------------------------------------------------
2. Xi: Win-win results key for China-US ties
   Source: China Daily
   URL: [link]
```

## Security Notes
- Never commit API keys or credentials to the repository
- Use environment variables for sensitive configuration
- Implement proper error handling for external API calls
- Consider rate limiting for external services
