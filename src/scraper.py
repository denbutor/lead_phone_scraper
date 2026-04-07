import requests
from bs4 import BeautifulSoup
import re


def fetch_page_content(url):
    """Отримує текст сторінки."""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    try:
        response = requests.get(url, headers=headers, timeout=15)
        if response.status_code == 200:
            return response.text
    except:
        pass
    return ""


def extract_phones(html_content):
    if not html_content:
        return []
    soup = BeautifulSoup(html_content, 'html.parser')
    text = soup.get_text(separator=' ')

    patterns = [
        r'\+\d{1,4}[-.\s]?\(?\d{1,3}?\)?[-.\s]?\d{1,4}[-.\s]?\d{1,4}[-.\s]?\d{1,9}',
        r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    ]

    found = []
    for pattern in patterns:
        found.extend(re.findall(pattern, text))

    return list(set(found))