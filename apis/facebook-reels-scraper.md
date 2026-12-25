# Facebook Reels Scraper

> Facebook reels of public pages and profiles as JSON: one row per reel with the view count as a number (96000, not "96K"), reactions, comments, shares, caption, date, length, video file, thumbnail, author and the page's follower count. Send a page link or a single reel link. No Facebook login, no cookie, no browser. 20 reels per request; the same engine has read 3,260 reels of one page, back to May 2019.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/facebook-reels-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Social
- **API host:** facebook-reels-scraper.p.rapidapi.com
- **Subscriptions:** 3 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-11-23
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 1,500 | $0.003327 | soft limit, billed per request |
| ULTRA | $29.99 | 9,256 | $0.00324 | soft limit, billed per request |
| MEGA | $99.99 | 30,861 | $0.00324 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Facebook Reels Scraper |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://facebook-reels-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: facebook-reels-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
