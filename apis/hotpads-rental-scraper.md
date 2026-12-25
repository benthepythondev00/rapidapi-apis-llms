# Hotpads Rental Scraper

> Hotpads rental scraper API for US cities and ZIPs: up to 20 JSON rows per POST with rent range, beds, baths, sqft, address, coordinates, listed_at and a 0-100 lead score. Filters for price, beds, property type, pets and sortBy; includeDetails adds pet policy, schools and move-in dates. No login.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Data
- **API host:** hotpads-rental-scraper.p.rapidapi.com
- **Subscriptions:** 1 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 1,500 | $0.003327 | soft limit, billed per request |
| ULTRA | $29.99 | 12,000 | $0.002499 | soft limit, billed per request |
| CUSTOM-RENTAL-BUNDLE | $32.5 | 12,000 | $0.002708 | soft limit, billed per request |
| MEGA | $99.99 | 45,449 | $0.0022 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Hotpads Scraper |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://hotpads-rental-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: hotpads-rental-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
