# Top 100 Movies Scraper

A small BeautifulSoup project that scrapes Empire's "100 Greatest Movies" list and saves it to `movies.txt`, ranked from 1 to 100.

```
1) The Godfather
2) The Empire Strikes Back
3) The Dark Knight
...
```

## Project structure

```
top-100-movies-scraper/
├── main.py
├── movies.txt
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/manas-yenegure/python-mini-projects.git
   cd python-mini-projects
   cd "Movie Selection"
   python main.py
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. (Optional) Set your own source URL
   ```bash
   cp .env.example .env
   ```
   If you skip this, the script uses the Wayback Machine snapshot of Empire's page.

## Usage

```bash
python main.py
```

This overwrites `movies.txt` with a fresh list.

## Why the Wayback Machine link?

Empire redesigned their site, so the original `h3.title` markup no longer exists on the live page. The archived snapshot from May 2020 still has it, so the scraper works as written.

## Notes

- The source page has a few numbering typos, so the script ignores the scraped numbers and ranks the movies by position instead.
- Files are read and written as UTF-8 so titles like Léon and Amélie come out right.
- Practice project from the 100 Days of Code course.
