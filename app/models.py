from pydantic import BaseModel
from typing import List, Optional

class Product(BaseModel):
    id: Optional[str]
    title: str
    price: Optional[float]
    url: Optional[str]
    image: Optional[str]
    description: Optional[str]

class Policy(BaseModel):
    type: str
    content: str
    url: Optional[str]

class FAQ(BaseModel):
    question: str
    answer: str

class SocialHandle(BaseModel):
    platform: str
    url: str

class ContactDetail(BaseModel):
    type: str
    value: str

class BrandContext(BaseModel):
    products: List[Product]
    hero_products: List[Product]
    policies: List[Policy]
    faqs: List[FAQ]
    social_handles: List[SocialHandle]
    contact_details: List[ContactDetail]
    brand_text: Optional[str]
    important_links: List[str]
