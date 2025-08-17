<<<<<<< HEAD
# Shopify Insights Fetcher

A FastAPI application to fetch and structure insights from Shopify stores without using the official Shopify API.

## Features
- Fetches product catalog, hero products, policies, FAQs, social handles, contact details, brand text, and important links.
- Returns structured JSON response.
- Robust error handling.

## Usage
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Run the API:
   ```
   uvicorn app.main:app --reload
   ```
3. Access `/fetch_brand_context?website_url=<shopify_store_url>`

## Project Structure
- `app/` - Main application code
- `tests/` - Unit tests

## Mandatory & Bonus Features
See assignment description for details.
=======
# Shopify-Store
Shopify Store Insights-Fetcher – A Python (FastAPI/Flask) app that extracts product data, policies, FAQs, and brand details from Shopify stores without using the official API, returning structured JSON insights with optional MySQL storage.
>>>>>>> 810b157b9a6533114d8efba2f829432802a4a25a
