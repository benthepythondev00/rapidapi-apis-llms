# Apartments.com Rent & Availability Monitor

> Apartments.com rentals API: US apartment rents, unit-level floor plans, open units, move-in specials, fees, pet policy and leasing phone as JSON. Up to 20 properties per request; hard-capped $0 BASIC tier (50 req/mo, no overages).

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/apartments-com-rent-availability-monitor
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Data
- **API host:** apartments-com-rent-availability-monitor.p.rapidapi.com
- **Subscriptions:** 1 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $9.99 | 3,000 | $0.00333 | soft limit, billed per request |
| ULTRA | $29.99 | 9,628 | $0.003115 | soft limit, billed per request |
| MEGA | $99.99 | 32,102 | $0.003115 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Apartments.com Scraper + Rent Change Monitor |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://apartments-com-rent-availability-monitor.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: apartments-com-rent-availability-monitor.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
