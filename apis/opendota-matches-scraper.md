# PDF Text Extractor

> PDF text extractor API: extract clean text, LLM-ready Markdown, structured tables and page-cited RAG chunks from PDF URLs, arXiv or journal article pages, or base64 files. One POST returns one JSON row per PDF page with OCR for scanned pages, pdfPassword decryption, page ranges and failure rows with errorCode. Up to 20 pages per request; no login. BASIC free, PRO from $4.99/mo.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/opendota-matches-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Artificial Intelligence/Machine Learning
- **API host:** opendota-matches-scraper.p.rapidapi.com
- **Subscriptions:** 1 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 1,500 | $0.003327 | soft limit, billed per request |
| ULTRA | $29.99 | 12,000 | $0.002499 | soft limit, billed per request |
| MEGA | $99.99 | 46,291 | $0.00216 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | PDF Text Extractor |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://opendota-matches-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: opendota-matches-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
