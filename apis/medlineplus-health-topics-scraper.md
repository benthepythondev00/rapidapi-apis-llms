# StreetEasy Scraper

> Scrape StreetEasy NYC apartment rentals by neighborhood, borough or search link. JSON rows carry gross and net effective rent, months free, lease term, beds, baths, sq ft, address, open house times and photos. Splits searches past the 1,100-listing cap. Up to 20 listings per request. No login.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/medlineplus-health-topics-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Data
- **API host:** medlineplus-health-topics-scraper.p.rapidapi.com
- **Subscriptions:** 1 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 284 | $0.01757 | soft limit, billed per request |
| ULTRA | $29.99 | 1,712 | $0.017518 | soft limit, billed per request |
| MEGA | $99.99 | 5,708 | $0.017518 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | StreetEasy Scraper |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://medlineplus-health-topics-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: medlineplus-health-topics-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
