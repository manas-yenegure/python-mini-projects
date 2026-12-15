import os
import re

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()

DEFAULT_URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"
URL = os.getenv("MOVIES_URL", DEFAULT_URL)
OUTPUT_FILE = "movies.txt"


def clean_title(raw_title):
    # the site's own numbering has typos, so I strip it and number the list myself
    return re.sub(r"^\d+\s*[):]\s*", "", raw_title).strip()


def get_movie_titles():
    response = requests.get(URL, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")
    headings = soup.find_all(name="h3", class_="title")

    # the site lists them 100 down to 1, so flip it
    return [clean_title(h.getText()) for h in headings][::-1]


def save_movies(titles):
    with open(OUTPUT_FILE, mode="w", encoding="utf-8") as file:
        for rank, title in enumerate(titles, start=1):
            file.write(f"{rank}) {title}\n")


if __name__ == "__main__":
    movies = get_movie_titles()
    save_movies(movies)
    print(f"Saved {len(movies)} movies to {OUTPUT_FILE}")
