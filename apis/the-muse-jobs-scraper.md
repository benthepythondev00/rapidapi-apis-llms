# Job Listings & Company Careers API (The Muse)

> The Muse API for job listings and company careers: search open jobs by title keyword, company, location (city or Remote), experience level and category. Each POST returns up to 20 JSON rows with title, company, locations, category, publication date, description, salary when published and apply URL. No login or proxy; free BASIC 10 requests/mo, PRO $4.99 for 878.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/the-muse-jobs-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Jobs
- **API host:** the-muse-jobs-scraper.p.rapidapi.com
- **Subscriptions:** 2 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 878 | $0.005683 | soft limit, billed per request |
| ULTRA | $29.99 | 5,279 | $0.005681 | soft limit, billed per request |
| MEGA | $99.99 | 17,603 | $0.00568 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | The Muse Jobs Scraper |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://the-muse-jobs-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: the-muse-jobs-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
