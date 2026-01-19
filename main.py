import requests
from bs4 import BeautifulSoup
from typing import List
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def scrape_hackernews() -> List[dict]:
    """
    Scrapes HackerNews stories from the main page.

    Returns:
        A list of dictionaries, where each dictionary represents a story with its title, URL, and score.
    """

    # Define the URL for the HackerNews main page
    url = "https://news.ycombinator.com/"

    try:
        # Send a GET request to the URL
        response = requests.get(url)

        # Check if the request was successful
        if response.status_code != 200:
            logger.error(f"Failed to retrieve data from {url}. Status code: {response.status_code}")
            return []

        # Parse the HTML content using BeautifulSoup
        soup = BeautifulSoup(response.content, "html.parser")

        # Find all story elements on the page
        stories = soup.find_all("tr", class_="athing")

        # Extract the title and URL of each story
        hackernews_stories: List[dict] = []
        for story in stories:
            title = story.find("a").text.strip()
            url = "https://news.ycombinator.com" + story.find("a")["href"]
            score = int(story.find("span", class_="score").text.strip().split()[0])
            hackernews_stories.append({"title": title, "url": url, "score": score})

        return hackernews_stories

    except requests.exceptions.RequestException as e:
        logger.error(f"Request exception: {e}")
        return []

def main() -> None:
    """
    The main entry point of the script.
    """

    # Scrape HackerNews stories
    hackernews_stories = scrape_hackernews()

    # Print the scraped stories
    for story in hackernews_stories:
        print(f"Title: {story['title']}, URL: {story['url']}, Score: {story['score']}")

if __name__ == "__main__":
    main()