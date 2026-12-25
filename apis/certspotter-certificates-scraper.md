# Cert Spotter & Certificate Transparency Log API

> Cert Spotter & Certificate Transparency Log API: search public CT log issuances for a domain and get SSL certificate rows as JSON. One POST returns up to 20 rows with 10 fields: id, revoked, dns_names, not_before, not_after, tbs_sha256, cert_sha256, pubkey_sha256, source and scraped_at. Use it for certificate transparency search, CT log lookup, subdomain enumeration and SSL certificate search. Free BASIC 10 requests/mo; PRO from $4.99.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/certspotter-certificates-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Tools
- **API host:** certspotter-certificates-scraper.p.rapidapi.com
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
| MEGA | $99.99 | 45,449 | $0.0022 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Certspotter Certificates Scraper |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://certspotter-certificates-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: certspotter-certificates-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
