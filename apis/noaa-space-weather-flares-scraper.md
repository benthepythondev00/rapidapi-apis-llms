# NOAA Space Weather Flares Scraper

> NOAA space weather flares API: fetch the latest GOES X-ray solar flare from NOAA SWPC in one POST. Returns one JSON row per call with begin, peak and end times, flare classes, X-ray ratios, satellite, source and scraped_at. No login or proxy; free BASIC 10 req/mo, PRO $4.99/1,500.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/noaa-space-weather-flares-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Tools
- **API host:** noaa-space-weather-flares-scraper.p.rapidapi.com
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
| POST | / | NOAA Space Weather Flares Scraper |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://noaa-space-weather-flares-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: noaa-space-weather-flares-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
