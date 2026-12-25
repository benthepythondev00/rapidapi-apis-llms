# Anime Search Scraper for AniList (Unofficial)

> AniList anime and manga scraper API without login: search by title or browse by season, year or genre and get up to 20 flat JSON rows per request with score, popularity, genres, studios, format, status, dates, episode or chapter count and cover image. Free BASIC plan: 10 requests a month; PRO $4.99 for 1,500.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/anilist-anime-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Social
- **API host:** anilist-anime-scraper.p.rapidapi.com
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
| POST | / | Anime & Manga Scraper for AniList Scores, Genres, Studios |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://anilist-anime-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: anilist-anime-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
