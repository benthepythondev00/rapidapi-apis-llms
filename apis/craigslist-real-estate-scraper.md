# Craigslist Real Estate Scraper

> Craigslist FSBO homes and rentals in any city as JSON, with neighborhood rent/price-vs-median benchmarks (neighborhood, medianGroup, medianGroupPrice, medianSampleSize, priceVsMedianPct, possibleScam), by-owner flag, 0-100 lead score, price, beds, baths, size, coordinates, photos, posting text, and poster phones/emails. Up to 10 results per request, as JSON. Structured fields and filters that Craigslist's 100-item RSS feed does not provide.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Data
- **API host:** craigslist-real-estate-scraper.p.rapidapi.com
- **Subscriptions:** 1 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-05
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $24.99 | 124 | $0.201532 | soft limit, billed per request |
| CUSTOM-RENTAL-BUNDLE | $32.49 | 374 | $0.086872 | soft limit, billed per request |
| ULTRA | $49 | 9,400 | $0.005213 | soft limit, billed per request |
| MEGA | $99 | 19,100 | $0.005183 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Craigslist Real Estate Scraper |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://craigslist-real-estate-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: craigslist-real-estate-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
