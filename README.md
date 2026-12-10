# Project 04 – Web Scraper for Headlines & Quotes

A beginner-friendly Python command-line scraper using **requests** and **BeautifulSoup**.

## Features
- Fetches technology/news headlines from Hacker News.
- Fetches quotes, authors, and tags from Quotes to Scrape.
- Handles timeouts, HTTP errors, and connection problems.
- Lets you choose how many records to collect (1–50).
- Saves results as clean `.txt` or structured `.json` files.
- Creates an `output/` folder automatically.

## Requirements
- Python 3.10+
- Internet connection

## Setup

Open this project folder in VS Code, then run:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

Choose headlines or quotes, select the number of items, and choose TXT or JSON.
Files are saved inside the `output` folder.

## Project structure

```text
project-04-web-scraper/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Notes
- The scraper accesses public pages for learning purposes. Be respectful of website
  terms, robots.txt, and rate limits. Do not send repeated rapid requests.
- Website HTML can change; if a site changes its page structure, selectors may need
  updating.
- Headlines are retrieved from Hacker News; quotes are retrieved from Quotes to Scrape.
