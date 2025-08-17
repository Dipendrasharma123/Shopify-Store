from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database import Base

class ProductORM(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True, autoincrement=True)
    shopify_id = Column(String(64))
    title = Column(String(255))
    price = Column(Float)
    url = Column(String(255))
    image = Column(String(255))
    description = Column(Text)
    brand_id = Column(Integer, ForeignKey('brands.id'))

class PolicyORM(Base):
    __tablename__ = 'policies'
    id = Column(Integer, primary_key=True, autoincrement=True)
    type = Column(String(64))
    content = Column(Text)
    url = Column(String(255))
    brand_id = Column(Integer, ForeignKey('brands.id'))

class FAQORM(Base):
    __tablename__ = 'faqs'
    id = Column(Integer, primary_key=True, autoincrement=True)
    question = Column(Text)
    answer = Column(Text)
    brand_id = Column(Integer, ForeignKey('brands.id'))

class SocialHandleORM(Base):
    __tablename__ = 'social_handles'
    id = Column(Integer, primary_key=True, autoincrement=True)
    platform = Column(String(64))
    url = Column(String(255))
    brand_id = Column(Integer, ForeignKey('brands.id'))

class ContactDetailORM(Base):
    __tablename__ = 'contact_details'
    id = Column(Integer, primary_key=True, autoincrement=True)
    type = Column(String(64))
    value = Column(String(255))
    brand_id = Column(Integer, ForeignKey('brands.id'))

class BrandORM(Base):
    __tablename__ = 'brands'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255))
    website_url = Column(String(255))
    brand_text = Column(Text)
    important_links = Column(Text)
    products = relationship('ProductORM', backref='brand')
    policies = relationship('PolicyORM', backref='brand')
    faqs = relationship('FAQORM', backref='brand')
    social_handles = relationship('SocialHandleORM', backref='brand')
    contact_details = relationship('ContactDetailORM', backref='brand')
