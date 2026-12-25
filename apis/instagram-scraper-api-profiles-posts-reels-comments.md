# Instagram Scraper API: Profiles, Posts, Reels, Comments

> Public Instagram data without login in one API: profiles, posts, reels, comments, post details and video files.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/instagram-scraper-api-profiles-posts-reels-comments
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Social
- **API host:** instagram-scraper-api-profiles-posts-reels-comments.p.rapidapi.com
- **Subscriptions:** 5 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 1,500 | $0.003327 | soft limit, billed per request |
| ULTRA | $29.99 | 10,456 | $0.002868 | soft limit, billed per request |
| MEGA | $99.99 | 34,864 | $0.002868 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | /benthepythondev~instagram-profile-scraper/run-sync-get-dataset-items | Profiles |
| POST | /benthepythondev~instagram-post-details-scraper/run-sync-get-dataset-items | Post Details |
| POST | /benthepythondev~instagram-comments-scraper/run-sync-get-dataset-items | Comments |
| POST | /benthepythondev~instagram-posts-scraper/run-sync-get-dataset-items | Posts |
| POST | /benthepythondev~instagram-video-downloader/run-sync-get-dataset-items | Video Files |
| POST | /benthepythondev~instagram-reels-scraper/run-sync-get-dataset-items | Reels |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://instagram-scraper-api-profiles-posts-reels-comments.p.rapidapi.com/benthepythondev~instagram-profile-scraper/run-sync-get-dataset-items" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: instagram-scraper-api-profiles-posts-reels-comments.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
