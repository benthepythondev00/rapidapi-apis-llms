# Pinterest Search Scraper: Pins, Creators & Ranks (No Login)

> Pinterest search API: send a keyword and get the public pins pinterest.com shows for it as JSON, each with title, description, original-size image URL, destination link, domain, creator name and follower count, board name and URL, and its rank in the results. No Pinterest login, app or token. 23 fields per pin, up to 20 pins per request. The Basic plan is free with 10 requests a month; PRO $4.99 for 1,764 requests.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/pinterest-search-scraper1
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Social
- **API host:** pinterest-search-scraper1.p.rapidapi.com
- **Subscriptions:** 3 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-05
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 1,764 | $0.002829 | soft limit, billed per request |
| ULTRA | $29.99 | 12,000 | $0.002499 | soft limit, billed per request |
| MEGA | $99.99 | 48,072 | $0.00208 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Pinterest Search Scraper |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://pinterest-search-scraper1.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: pinterest-search-scraper1.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## What data does it extract?

One `POST /` call returns a JSON array with up to 20 pin objects. Each pin has 23 flat fields:

- **Pin:** `id`, `url`, `title`, `description`, `destination_url`, `domain`, `image_url`, `image_width`, `image_height`, `created_at`, `repin_count`, `reaction_counts`
- **Creator:** `pinner_id`, `pinner_username`, `pinner_name`, `pinner_followers`, `pinner_profile_url`
- **Board:** `board_id`, `board_name`, `board_url`
- **Search context:** `search_query`, `rank`, `scraped_at`

`image_url` is the highest-resolution public image link; image files are not downloaded. Missing upstream values stay `null`: `destination_url` on pins with no source link, and `repin_count` when Pinterest omits saves. One request returns up to 20 pins in total, and every pin carries the `search_query` and `rank` it was found for.

## No-OAuth quickstart

The official Pinterest API (v5) requires a Business account, OAuth 2.0, and app review for Standard Access. This listing works with no login: there is no Pinterest account, cookie, OAuth 2.0 token, Business account, or app review. The only credential is your RapidAPI key.

1. Subscribe to the free BASIC plan (10 requests a month) on the canonical listing and copy your `x-rapidapi-key`.
2. Send one `POST /` request with a JSON body:

```bash
curl --request POST --url https://pinterest-search-scraper1.p.rapidapi.com/ \
  --header 'Content-Type: application/json' \
  --header 'x-rapidapi-host: pinterest-search-scraper1.p.rapidapi.com' \
  --header 'x-rapidapi-key: YOUR_KEY' \
  --data '{"queries": ["web scraping"], "maxResultsPerQuery": 3, "maxPagesPerQuery": 1}'
```

Tested on 2026-12-20: this request returned HTTP 201 with 3 pins in 4.2 seconds and 23 fields per pin. Rank 1 was `Web Scraping with Python in 5 Simple Steps`, a 1024x1536 image from i.pinimg.com/originals published by `neuralnotes_ai` (69 followers) on the board `AI Notes & Projects`; `destination_url` and `repin_count` came back null because Pinterest leaves them empty on that pin.

The request fields are `queries` (up to 50 keywords or phrases), `maxResultsPerQuery` (1 to 20 per request) and `maxPagesPerQuery` (1 to 50). One request returns at most 20 pins in total.

## Pinterest official API (v5) vs this listing

| | Official Pinterest API (v5) | This listing |
| --- | --- | --- |
| Access requirement | Business account required | No Pinterest login or Business account needed |
| Authentication | OAuth 2.0 | RapidAPI `x-rapidapi-key` header only |
| Approval | App review required for Standard Access | Subscribe on RapidAPI and call immediately |
| Output | Official v5 API endpoints | Up to 20 public pins per request, 23 fields per pin including `search_query` and `rank` |

The official Pinterest API (v5) requires a Business account, OAuth 2.0, and app review for Standard Access; this listing works with no login and no OAuth 2.0 setup. This listing is independent and not affiliated with Pinterest.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
