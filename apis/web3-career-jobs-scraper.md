# Trulia Rental Scraper & Price Change Monitor

> Trulia API for US rentals: address, rent, beds, baths, square footage, availability, days on market, agent, photos and coordinates as JSON. Any US city, ZIP code or pasted Trulia search URL, up to 20 listings per request. A rent monitor returns only the listings that are new, dropped in price, rose in price or left the market, with the previous rent and the percent change.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/web3-career-jobs-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Data
- **API host:** web3-career-jobs-scraper.p.rapidapi.com
- **Subscriptions:** 2 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 1,500 | $0.003327 | soft limit, billed per request |
| ULTRA | $29.99 | 12,000 | $0.002499 | soft limit, billed per request |
| MEGA | $99.99 | 50,000 | $0.002 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Search rentals |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://web3-career-jobs-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: web3-career-jobs-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
