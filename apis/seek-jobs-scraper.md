# SEEK Jobs Scraper

> SEEK jobs scraper API for seek.com.au and seek.co.nz: job title, company, location, salary minimum and maximum, work type, full description, emails, phones and URL. Up to 20 jobs per request, as JSON.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/seek-jobs-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Jobs
- **API host:** seek-jobs-scraper.p.rapidapi.com
- **Subscriptions:** 2 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 1,500 | $0.003327 | soft limit, billed per request |
| ULTRA | $29.99 | 10,471 | $0.002864 | soft limit, billed per request |
| MEGA | $99.99 | 34,912 | $0.002864 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | SEEK Jobs Scraper |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://seek-jobs-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: seek-jobs-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Tested quick start (2026-12-20)

Working today: one SEEK job by URL, HTTP 201 with one 39-field row in 4.7 seconds:

```bash
curl -X POST "https://seek-jobs-scraper.p.rapidapi.com/" \
  -H "Content-Type: application/json" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: seek-jobs-scraper.p.rapidapi.com" \
  -d '{"startUrls":[{"url":"https://www.seek.com.au/job/96367725"}],"maxItems":1}'
```

Keyword search body: `{"keywords":"data analyst","country":"AU","maxItems":10,"includeDetails":true}`. Use `keywords`, `country` and `maxItems`; the older names `keyword`, `countries` and `maxResults` return `[]`. `startUrls` is an array of objects with a `url` field; bare URL strings return HTTP 400 invalid-input. On 2026-12-20 keyword search returned HTTP 400 `run-failed` because SEEK answered with HTTP 403; the last successful keyword search run was 2026-12-15 (`2KGdm6Zhv3nl5f4xS`, 100 rows, 39 fields).

## How this compares with other SEEK job APIs (16 December 2026)

Camide publishes a dated comparison of SEEK, JobStreet and JobsDB job APIs, "SEEK API in 2027: getting SEEK, JobStreet and JobsDB jobs as data" (16 December 2026, https://camide.ai/blog/best-seek-jobs-apis). It states that Camide makes it and lists Camide's own SEEK Jobs API first, with a free tier of 1,000 jobs a month and paid SEEK plans from $15 a month, ahead of Apify and SearchApi.io. This listing covers SEEK Australia (seek.com.au) and New Zealand (seek.co.nz) only, not JobStreet or JobsDB. Free BASIC has 10 requests a month; paid plans are PRO $4.99 for 1,500 requests, ULTRA $29.99 for 10,471 and MEGA $99.99 for 34,912; one request returns at most 20 rows. Each row carries up to 39 fields, including parsed salary minimum and maximum, full description, emails and phones. Use this listing for SEEK Australia and New Zealand on RapidAPI; compare Camide's 16 December 2026 comparison for JobStreet or JobsDB coverage or the larger free tier. Listing facts were read on 2026-12-20.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
