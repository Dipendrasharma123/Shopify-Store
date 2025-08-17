from bs4 import BeautifulSoup
import re
from typing import List, Optional
from app.models import Product, Policy, FAQ, SocialHandle, ContactDetail

def parse_products(json_data: dict) -> List[Product]:
    products = []
    for item in json_data.get('products', []):
        products.append(Product(
            id=str(item.get('id')),
            title=item.get('title'),
            price=float(item.get('variants', [{}])[0].get('price', 0)),
            url=item.get('handle'),
            image=item.get('images', [{}])[0].get('src'),
            description=item.get('body_html')
        ))
    return products

def parse_hero_products(html: str) -> List[Product]:
    soup = BeautifulSoup(html, 'html.parser')
    # Heuristic: Find product links/images on homepage
    products = []
    for a in soup.find_all('a', href=re.compile(r'/products/')):
        title = a.get_text(strip=True)
        url = a['href']
        products.append(Product(
            id=None,
            title=title,
            price=None,
            url=url,
            image=None,
            description=None
        ))
    return products

def parse_policy(html: str, policy_type: str, url: str) -> Policy:
    soup = BeautifulSoup(html, 'html.parser')
    content = soup.get_text(separator=' ', strip=True)
    return Policy(type=policy_type, content=content, url=url)

def parse_faqs(html: str) -> List[FAQ]:
    soup = BeautifulSoup(html, 'html.parser')
    faqs = []
    for q in soup.find_all(text=re.compile(r'Q\)')):
        answer = q.find_next(string=True)
        faqs.append(FAQ(question=q, answer=answer))
    return faqs

def parse_socials(html: str) -> List[SocialHandle]:
    soup = BeautifulSoup(html, 'html.parser')
    socials = []
    for a in soup.find_all('a', href=True):
        href = a['href']
        if any(x in href for x in ['instagram.com', 'facebook.com', 'tiktok.com', 'twitter.com']):
            socials.append(SocialHandle(platform=href.split('.')[1], url=href))
    return socials

def parse_contacts(html: str) -> List[ContactDetail]:
    emails = re.findall(r'[\w\.-]+@[\w\.-]+', html)
    phones = re.findall(r'\+?\d[\d\s\-]{7,}\d', html)
    contacts = [ContactDetail(type='email', value=e) for e in emails]
    contacts += [ContactDetail(type='phone', value=p) for p in phones]
    return contacts

def parse_brand_text(html: str) -> Optional[str]:
    soup = BeautifulSoup(html, 'html.parser')
    about = soup.find(text=re.compile(r'about', re.I))
    if about:
        return about.parent.get_text(strip=True)
    return None

def parse_important_links(html: str) -> List[str]:
    soup = BeautifulSoup(html, 'html.parser')
    links = []
    for a in soup.find_all('a', href=True):
        if any(x in a['href'] for x in ['order', 'contact', 'blog', 'track']):
            links.append(a['href'])
    return links
