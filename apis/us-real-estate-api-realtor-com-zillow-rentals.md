# US Real Estate API: Realtor.com, Zillow, Rentals

> Realtor.com, Zillow and US rentals (HotPads, PadMapper, Apartments.com) under one RapidAPI key: homes for sale, sold homes and rentals with price, beds, baths, size, address, coordinates, photos, agents and full property records. No login, no proxies to run.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/us-real-estate-api-realtor-com-zillow-rentals
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Data
- **API host:** us-real-estate-api-realtor-com-zillow-rentals.p.rapidapi.com
- **Subscriptions:** 4 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-22
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $49 | 13,900 | $0.003525 | hard cap |
| ULTRA | $99 | 28,200 | $0.003511 | soft limit, billed per request |
| MEGA | $249 | 70,900 | $0.003512 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | /benthepythondev~zillow-detail-scraper/run-sync-get-dataset-items | Zillow Property Details |
| POST | /benthepythondev~padmapper-rental-scraper/run-sync-get-dataset-items | PadMapper Rentals |
| POST | /benthepythondev~zillow-scraper/run-sync-get-dataset-items | Zillow Search |
| POST | /benthepythondev~apartments-com-rent-monitor/run-sync-get-dataset-items | Apartments.com Rentals |
| POST | /benthepythondev~zillow-rentals-scraper/run-sync-get-dataset-items | Zillow Rentals |
| POST | /benthepythondev~realtor-com-scraper/run-sync-get-dataset-items | Realtor.com |
| POST | /benthepythondev~hotpads-rental-scraper/run-sync-get-dataset-items | HotPads Rentals |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://us-real-estate-api-realtor-com-zillow-rentals.p.rapidapi.com/benthepythondev~zillow-detail-scraper/run-sync-get-dataset-items" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: us-real-estate-api-realtor-com-zillow-rentals.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
