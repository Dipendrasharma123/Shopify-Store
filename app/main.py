
from fastapi import FastAPI, HTTPException, Query
from app.services.brand_service import get_brand_context
from app.services.competitor_service import find_competitor_urls
from pydantic import BaseModel

app = FastAPI()

class BrandContextResponse(BaseModel):
    success: bool
    data: dict = None
    error: str = None


@app.get("/fetch_brand_context", response_model=BrandContextResponse)
def fetch_brand_context(website_url: str = Query(..., description="Shopify store URL")):
    try:
        brand_context = get_brand_context(website_url)
        if not brand_context:
            raise HTTPException(status_code=401, detail="Website not found or not a Shopify store.")
        return BrandContextResponse(success=True, data=brand_context)
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Bonus: Competitor analysis endpoint
@app.get("/fetch_competitors", response_model=BrandContextResponse)
def fetch_competitors(website_url: str = Query(..., description="Shopify store URL")):
    try:
        competitor_urls = find_competitor_urls(website_url)
        competitors = []
        for url in competitor_urls:
            try:
                data = get_brand_context(url)
                if data:
                    competitors.append({"url": url, "data": data})
            except Exception:
                continue
        return BrandContextResponse(success=True, data={"competitors": competitors})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
