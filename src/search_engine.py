import re
import requests
from bs4 import BeautifulSoup
from googlesearch import search


def find_phone_on_page(url):
    try:
        response = requests.get(url, timeout=10, headers={'User-Agent': 'Mozilla/5.0'})
        if response.status_code != 200:
            return None

        soup = BeautifulSoup(response.text, 'html.parser')
        phone_pattern = r'\+?\d{1,4}[\s.-]?\(?\d{1,4}?\)?[\s.-]?\d{1,4}[\s.-]?\d{1,9}'
        phones = re.findall(phone_pattern, soup.get_text())

        return list(set(phones))
    except Exception:
        return []


def get_potential_sources(domain):
    query = f"{domain} contact phone number"
    try:
        return [url for url in search(query, num_results=5)]
    except Exception:
        return []