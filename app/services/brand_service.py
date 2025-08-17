
from app.scraper.fetcher import fetch_json, fetch_html
from app.scraper.parsers import (
    parse_products, parse_hero_products, parse_policy, parse_faqs,
    parse_socials, parse_contacts, parse_brand_text, parse_important_links
)
from app.models import BrandContext
from app.db.database import SessionLocal
from app.db.models import BrandORM, ProductORM, PolicyORM, FAQORM, SocialHandleORM, ContactDetailORM


def get_brand_context(website_url: str) -> dict:
    # 1. Fetch product catalog
    products_json = fetch_json(f"{website_url.rstrip('/')}/products.json")
    if not products_json:
        return None
    products = parse_products(products_json)

    # 2. Fetch homepage HTML
    homepage_html = fetch_html(website_url)
    hero_products = parse_hero_products(homepage_html) if homepage_html else []

    # 3. Policies
    policies = []
    for policy_type in ['privacy-policy', 'refund-policy', 'return-policy']:
        policy_url = f"{website_url.rstrip('/')}/{policy_type}"
        html = fetch_html(policy_url)
        if html:
            policies.append(parse_policy(html, policy_type, policy_url))

    # 4. FAQs
    faqs = parse_faqs(homepage_html) if homepage_html else []

    # 5. Social Handles
    socials = parse_socials(homepage_html) if homepage_html else []

    # 6. Contact Details
    contacts = parse_contacts(homepage_html) if homepage_html else []

    # 7. Brand Text
    brand_text = parse_brand_text(homepage_html) if homepage_html else None

    # 8. Important Links
    important_links = parse_important_links(homepage_html) if homepage_html else []

    # Persist to DB
    db = SessionLocal()
    try:
        brand = BrandORM(
            name=website_url.split('//')[-1].split('/')[0],
            website_url=website_url,
            brand_text=brand_text,
            important_links=','.join(important_links)
        )
        db.add(brand)
        db.flush()  # get brand.id

        for p in products:
            db.add(ProductORM(
                shopify_id=p.id,
                title=p.title,
                price=p.price,
                url=p.url,
                image=p.image,
                description=p.description,
                brand_id=brand.id
            ))
        for hp in hero_products:
            db.add(ProductORM(
                shopify_id=hp.id,
                title=hp.title,
                price=hp.price,
                url=hp.url,
                image=hp.image,
                description=hp.description,
                brand_id=brand.id
            ))
        for pol in policies:
            db.add(PolicyORM(
                type=pol.type,
                content=pol.content,
                url=pol.url,
                brand_id=brand.id
            ))
        for faq in faqs:
            db.add(FAQORM(
                question=faq.question,
                answer=faq.answer,
                brand_id=brand.id
            ))
        for soc in socials:
            db.add(SocialHandleORM(
                platform=soc.platform,
                url=soc.url,
                brand_id=brand.id
            ))
        for c in contacts:
            db.add(ContactDetailORM(
                type=c.type,
                value=c.value,
                brand_id=brand.id
            ))
        db.commit()
    except Exception as e:
        db.rollback()
        raise e
    finally:
        db.close()

    return BrandContext(
        products=products,
        hero_products=hero_products,
        policies=policies,
        faqs=faqs,
        social_handles=socials,
        contact_details=contacts,
        brand_text=brand_text,
        important_links=important_links
    ).dict()
