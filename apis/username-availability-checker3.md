# ImmoScout24 Scraper: Rent & Price Change Monitor

> Track ImmoScout24 (Germany and Austria) rental and sale listings and get only what changed: new listings, price drops, price increases and removed ads, each with the old price, the percent change, rooms, beds, baths, availability, days on market and URL. Up to 20 listings per sweep, as JSON.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/username-availability-checker3
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Data
- **API host:** username-availability-checker3.p.rapidapi.com
- **Subscriptions:** 1 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-11-29
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 399 | $0.012506 | soft limit, billed per request |
| ULTRA | $29.99 | 2,403 | $0.01248 | soft limit, billed per request |
| MEGA | $99.99 | 8,012 | $0.01248 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | ImmoScout24 change sweep |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://username-availability-checker3.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: username-availability-checker3.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
