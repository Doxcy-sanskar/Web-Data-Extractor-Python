# Web Scraper Project

## Overview
Python web scraping example using BeautifulSoup and requests. Scrapes quotes from http://quotes.toscrape.com/.

## Setup
1. cd web_scraper
2. python -m venv venv
3. venv\\Scripts\\activate (Windows)
4. pip install -r requirements.txt

## Usage
**Easy**: Double-click `run.bat` (auto fixes venv, installs deps, runs scraper).

**Manual**:
1. Disable Python alias: Windows Settings > Apps > "App execution aliases" > Turn OFF python.exe/python3.exe
2. `py -m venv venv`
3. `venv\Scripts\activate.bat`
4. `pip

Outputs 'quotes.json' and 'quotes.csv' with custom dataset: quote text, author.

## Features
- Parses HTML structure (div.quote)
- Extracts text, author
- Handles basic pagination
- Saves custom datasets (JSON/CSV)
- Error handling, respectful delays
