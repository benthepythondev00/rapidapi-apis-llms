# Rental Price Monitor (Redfin & HotPads)

> Redfin and HotPads rental price monitor API for US detached single-family houses: one POST returns deduplicated house rows with rent, beds, baths, sqft, redfin_url and hotpads_url, then only new, price_drop, price_increase and removed change events plus honest days-on-market fields. Up to 20 rows per request; no login. BASIC free, PRO from $25/mo.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/slovenia-open-data-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Data
- **API host:** slovenia-open-data-scraper.p.rapidapi.com
- **Subscriptions:** 1 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $25 | 9,014 | $0.002773 | soft limit, billed per request |
| ULTRA | $75 | 27,043 | $0.002773 | soft limit, billed per request |
| MEGA | $150 | 54,086 | $0.002773 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Rental Price Monitor (Redfin & HotPads) |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://slovenia-open-data-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: slovenia-open-data-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
