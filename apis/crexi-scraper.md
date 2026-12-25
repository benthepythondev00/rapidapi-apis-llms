# Realestate.com.au Monitor

> Monitor realestate.com.au rent, buy and sold listings by Australian suburb, postcode or search URL and get only what changed since your last run: new listings, price changes with previous price and delta, new sold comps and delisted rows. Up to 20 rows per request, as JSON. No login.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/crexi-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Data
- **API host:** crexi-scraper.p.rapidapi.com
- **Subscriptions:** 1 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-11-28
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 4 | $0 | hard cap |
| PRO | $25 | 464 | $0.053879 | soft limit, billed per request |
| ULTRA | $75 | 1,392 | $0.053879 | soft limit, billed per request |
| MEGA | $150 | 2,784 | $0.053879 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Realestate.com.au Monitor |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://crexi-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: crexi-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
