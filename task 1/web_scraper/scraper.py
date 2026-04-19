import requests
from bs4 import BeautifulSoup
import json
import csv
import time
from typing import List, Dict

def scrape_quotes(url: str) -> List[Dict]:
    """
    Scrape quotes from quotes.toscrape.com.
    Handles HTML structure: div.quote > span.text, small.author
    """
    quotes = []
    page = 1
    
    while url:
        print(f"Scraping page {page}...")
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        response = requests.get(url, headers=headers)
        
        if response.status_code != 200:
            print(f"Failed to fetch page {page}")
            break
        
        soup = BeautifulSoup(response.content, 'lxml')
        quote_elements = soup.find_all('div', class_='quote')
        
        for quote_elem in quote_elements:
            text_elem = quote_elem.find('span', class_='text')
            author_elem = quote_elem.find('small', class_='author')
            
            if text_elem and author_elem:
                quotes.append({
                    'text': text_elem.get_text(),
                    'author': author_elem.get_text()
                })
        
        # Pagination
        next_button = soup.find('li', class_='next')
        if next_button:
            next_link = next_button.find('a')
            url = 'http://quotes.toscrape.com' + next_link.get('href') if next_link else None
        else:
            url = None
        
        page += 1
        time.sleep(1)  # Respectful delay
    
    return quotes

def save_to_json(quotes: List[Dict], filename: str = 'quotes.json'):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(quotes, f, indent=2, ensure_ascii=False)

def save_to_csv(quotes: List[Dict], filename: str = 'quotes.csv'):
    if quotes:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=['text', 'author'])
            writer.writeheader()
            writer.writerows(quotes)

if __name__ == '__main__':
    url = 'http://quotes.toscrape.com/'
    try:
        quotes = scrape_quotes(url)
        print(f"Scraped {len(quotes)} quotes.")
        
        save_to_json(quotes)
        save_to_csv(quotes)
        print("Datasets saved: quotes.json, quotes.csv")
    except Exception as e:
        print(f"Error: {e}")
