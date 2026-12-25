# Job Search API: Indeed, LinkedIn, Reed, Seek and ATS Boards

> Job postings from Indeed, LinkedIn, Reed, Seek, Wellfound, Welcome to the Jungle and the career pages of companies on Greenhouse, Workday and other applicant tracking systems, in one API.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/job-search-api-indeed-linkedin-reed-seek-and-ats-boards
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Jobs
- **API host:** job-search-api-indeed-linkedin-reed-seek-and-ats-boards.p.rapidapi.com
- **Subscriptions:** 131 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $19 | 400 | $0.0475 | soft limit, billed per request |
| ULTRA | $49 | 1,000 | $0.049 | soft limit, billed per request |
| MEGA | $149 | 3,000 | $0.049667 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | /benthepythondev~welcome-to-the-jungle-jobs-scraper/run-sync-get-dataset-items | Welcome to the Jungle |
| POST | /benthepythondev~indeed-jobs-scraper/run-sync-get-dataset-items | Indeed |
| POST | /benthepythondev~linkedin-jobs-scraper/run-sync-get-dataset-items | LinkedIn |
| POST | /benthepythondev~workday-jobs-scraper/run-sync-get-dataset-items | Workday |
| POST | /benthepythondev~ats-jobs-aggregator/run-sync-get-dataset-items | ATS Career Pages |
| POST | /benthepythondev~reed-jobs-scraper/run-sync-get-dataset-items | Reed |
| POST | /benthepythondev~wellfound-jobs-scraper/run-sync-get-dataset-items | Wellfound |
| POST | /benthepythondev~greenhouse-jobs-scraper/run-sync-get-dataset-items | Greenhouse |
| POST | /benthepythondev~seek-jobs-scraper/run-sync-get-dataset-items | SEEK |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://job-search-api-indeed-linkedin-reed-seek-and-ats-boards.p.rapidapi.com/benthepythondev~welcome-to-the-jungle-jobs-scraper/run-sync-get-dataset-items" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: job-search-api-indeed-linkedin-reed-seek-and-ats-boards.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
