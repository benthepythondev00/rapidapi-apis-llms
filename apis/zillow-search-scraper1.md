# Zillow Search Scraper

> Zillow homes for sale and recently sold homes by city, ZIP code or search link: price, address, beds, baths, living area, home type, days on Zillow, broker and coordinates. Optional full details with agent phone, price history and schools. As JSON, no login.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/zillow-search-scraper1
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Data
- **API host:** zillow-search-scraper1.p.rapidapi.com
- **Subscriptions:** 3 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-05
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $9.99 | 3,333 | $0.002997 | soft limit, billed per request |
| ULTRA | $29.99 | 10,000 | $0.002999 | soft limit, billed per request |
| MEGA | $99.99 | 34,000 | $0.002941 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Search homes |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://zillow-search-scraper1.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: zillow-search-scraper1.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
