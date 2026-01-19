# HackerNews Scraper
======================
A simple Python script to scrape the latest stories from [Hacker News](https://news.ycombinator.com/).

### Features

* Scrape the latest top stories from Hacker News
* Handles pagination and dynamic loading of new content
* Stores scraped data in a CSV file for future reference

### Installation

```bash
pip install -r requirements.txt
```

### Usage Examples

```python
from hackernews_scraper import HNScraper

scraper = HNScraper()
top_stories = scraper.get_top_stories()

for story in top_stories:
    print(story['title'])

# Save scraped data to CSV file
scraper.save_to_csv('hacker_news.csv')
```

### Requirements

* Python 3.8+
* `requests` and `beautifulsoup4` libraries for web scraping

### Notes

This script is intended for educational purposes only and should not be used for commercial or malicious activities.

Contributions are welcome!