import requests
from bs4 import BeautifulSoup
from typing import List

def find_competitor_urls(brand_url: str) -> List[str]:
    # Simple web search for competitors using Google (can be improved)
    query = f"site:webinopoly.com Shopify competitors {brand_url}"
    search_url = f"https://www.google.com/search?q={query}"
    headers = {"User-Agent": "Mozilla/5.0"}
    resp = requests.get(search_url, headers=headers)
    soup = BeautifulSoup(resp.text, 'html.parser')
    urls = []
    for a in soup.find_all('a', href=True):
        href = a['href']
        if 'shopify' in href and href.startswith('http'):
            urls.append(href)
    return list(set(urls))[:5]  # Return top 5 competitors
