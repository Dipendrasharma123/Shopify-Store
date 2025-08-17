import pytest
from app.scraper.fetcher import fetch_json, fetch_html

def test_fetch_json():
    url = "https://memy.co.in/products.json"
    data = fetch_json(url)
    assert isinstance(data, dict)
    assert 'products' in data

def test_fetch_html():
    url = "https://memy.co.in"
    html = fetch_html(url)
    assert isinstance(html, str)
    assert '<html' in html
