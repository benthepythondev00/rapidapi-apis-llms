# Arbeitnow EU Jobs Scraper

> Extract job listings from Arbeitnow, one of Europe's leading job boards with thousands of tech positions. Up to 20 results per request, as JSON.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/arbeitnow-eu-jobs-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Jobs
- **API host:** arbeitnow-eu-jobs-scraper.p.rapidapi.com
- **Subscriptions:** 3 (includes the provider's own free subscription)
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
| POST | / | Arbeitnow EU Jobs Scraper |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://arbeitnow-eu-jobs-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: arbeitnow-eu-jobs-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Tested request and response (2026-12-22)

One `POST /` request to `arbeitnow-eu-jobs-scraper.p.rapidapi.com` returns a JSON array of job rows, at most 20 per request. The JSON body accepts `tags`, `company`, `location`, `remoteOnly`, `maxResults` (integer 1 to 20, default 20 on this RapidAPI endpoint) and `maxPages` (integer 1 to 20, default 5). No Arbeitnow account, login, cookie, API key or proxy is needed on your side; only your RapidAPI key.

```bash
curl --request POST --url https://arbeitnow-eu-jobs-scraper.p.rapidapi.com/ \
  --header 'Content-Type: application/json' \
  --header 'x-rapidapi-host: arbeitnow-eu-jobs-scraper.p.rapidapi.com' \
  --header 'x-rapidapi-key: YOUR_KEY' \
  --data '{"tags": ["Business Operations"], "maxResults": 2, "maxPages": 1}'
```

Tested through the RapidAPI gateway on 2026-12-22 with that body: HTTP 201 in 3.63 seconds, 1 row (1,946 bytes) and 9 fields in the row. The row was `Senior Business Operations Manager - all genders` at `ADBAKER`, location `Cologne`, `remote` false, tags `["Business Operations"]`, `created_at` 1797969663 (`2026-12-22T20:01:03+00:00`) and a 1,500-character description ending mid-word. An empty JSON body `{}` answered HTTP 201 in 5.61 seconds with 20 rows (38,208 bytes) using the default `maxResults` 20. `{"maxResults": 2, "maxPages": 1}` answered HTTP 201 in 4.14 seconds with 2 rows (3,797 bytes). `{"tags": ["Engineering"], "maxResults": 5, "maxPages": 1}` answered HTTP 201 in 4.46 seconds with 5 rows (9,915 bytes), the first at `AeroDesignWorks GmbH`, `Köln`, tags `["Engineering", "high school coursework"]`. `{"maxResults": 25, "maxPages": 1}` and `{"maxResults": 500, "maxPages": 1}` both answered HTTP 201 with 20 rows (38,208 and 38,339 bytes), so 20 rows is the live cap per request. A filter with no matches returned HTTP 201 with one `status` row instead of an empty array, and invalid input returned HTTP 400.

### Response fields

Every job row contains these 9 fields in this order:

| Field | Type | Description | Example |
|---|---|---|---|
| `slug` | string | Stable job identifier on Arbeitnow | `senior-business-operations-manager-all-genders-cologne-291098` |
| `title` | string | Job title as posted | `Senior Business Operations Manager - all genders` |
| `company_name` | string | Hiring company | `ADBAKER` |
| `location` | string | City or region as listed; can be empty | `Cologne` |
| `remote` | boolean | Whether the role is marked remote | `false` |
| `tags` | array of strings | Arbeitnow tag names (categories and skills) | `["Business Operations"]` |
| `description` | string | Plain text with HTML tags stripped, capped at 1,500 characters | `join the team Du hast gern zwei Schritte Vorsprung?...` |
| `url` | string | Absolute canonical Arbeitnow job page | `https://www.arbeitnow.com/jobs/companies/adbaker/senior-business-operations-manager-all-genders-cologne-291098` |
| `created_at` | integer | Posting time as Unix epoch seconds in UTC | `1797969663` (`2026-12-22T20:01:03+00:00`) |

### Tested row (2026-12-22)

The single row returned by the Business Operations example above, description shortened for reading:

```json
{
  "slug": "senior-business-operations-manager-all-genders-cologne-291098",
  "title": "Senior Business Operations Manager - all genders",
  "company_name": "ADBAKER",
  "location": "Cologne",
  "remote": false,
  "tags": [
    "Business Operations"
  ],
  "description": "join the team Du hast gern zwei Schritte Vorsprung? Du siehst einen vollen Posteingang und weißt sofort, was wichtig ist, was dringend ist und was gar nicht erst beim CEO landen muss? Dann bist du bei uns genau richtig! Als Senior...",
  "url": "https://www.arbeitnow.com/jobs/companies/adbaker/senior-business-operations-manager-all-genders-cologne-291098",
  "created_at": 1797969663
}
```

The tested row URL answered HTTP 200 on 2026-12-22, and the upstream public feed at `https://www.arbeitnow.com/api/job-board-api` answered HTTP 200 the same day.

## Request

`POST /` with a JSON body. Every field is optional; defaults and bounds are shown below.

| Field | Type | Default | Range or note |
|---|---|---|---|
| `tags` | array of strings | `[]` | Exact tag names matched case-insensitively (any match), for example `["Engineering"]`. Not free-text search and not substrings. |
| `company` | string | none | Case-insensitive substring match on company name |
| `location` | string | none | Case-insensitive substring match on location text, for example `Berlin`, `London` or `Germany` |
| `remoteOnly` | boolean | `false` | Keep only jobs where `remote` is true |
| `maxResults` | integer | `20` | 1 to 20. A request returns at most 20 rows. |
| `maxPages` | integer | `5` | 1 to 20. Each feed page holds up to 300 jobs. |

## Units and edge cases

- Every row has 9 fields in the order listed above: `slug`, `title`, `company_name`, `location`, `remote`, `tags`, `description`, `url`, `created_at`.
- `created_at` is a Unix timestamp in seconds in UTC: `1797969663` is `2026-12-22T20:01:03+00:00`; the first Engineering row had `1797949210` (`2026-12-22T14:20:10+00:00`). `remote` is a boolean (`false` on the tested Business Operations and Engineering rows). `tags` is an array of strings.
- `description` is plain text with HTML tags replaced by spaces and whitespace collapsed, shortened to 1,500 characters. Tested rows were exactly 1,500 characters and could end mid-word, so check descriptions before displaying them verbatim.
- `url` is the absolute canonical Arbeitnow job page; `slug` is the stable identifier for deduplicating rows across requests.
- `maxResults` is 1 to 20 with default 20 in the published schema. `{"maxResults": 25, "maxPages": 1}` and `{"maxResults": 500, "maxPages": 1}` returned HTTP 201 with 20 rows (38,208 and 38,339 bytes): 20 rows is the live cap per request. An empty body `{}` returned HTTP 201 in 5.61 seconds with 20 rows (38,208 bytes). `maxPages` is 1 to 20 with default 5; each feed page holds up to 300 jobs and filters run on each fetched page before `maxResults` stops the run.
- Filters match in memory on each fetched page. `tags` matches exact tag names case-insensitively, not substrings; `company` and `location` are case-insensitive substring matches; `remoteOnly` keeps only `remote: true`. On 2026-12-22, `{"tags": ["Business Operations"], "maxResults": 2, "maxPages": 1}` returned 1 matching row, while `{"tags": ["python"], "maxResults": 3, "maxPages": 1}` matched no job on page 1 and returned the status row below.
- No match: `{"tags": ["Engineering"], "location": "Berlin", "remoteOnly": true, "maxResults": 5, "maxPages": 1}` answered HTTP 201 in 4.57 seconds with one status row (100 bytes, 2 fields) instead of an empty array: `{"status": "no_results", "message": "The run finished and found no results for this input."}`. `{"company": "Proxima", "maxResults": 2, "maxPages": 1}` returned the same status row in 3.89 seconds. Check for `status` before treating a row as a job.
- Invalid input returns HTTP 400 with a message naming the field: `{"maxResults": 0}` answered in 0.39 seconds (122 bytes) with `{"error":{"type":"invalid-input","message":"Input is not valid: Field input.maxResults must be >= 1"}}`; `{"maxPages": 25}` answered in 0.39 seconds (121 bytes) with `Input is not valid: Field input.maxPages must be <= 20`; `{"maxResults": "abc"}` answered in 0.43 seconds (125 bytes) with `Input is not valid: Field input.maxResults must be integer`.
- Successful gateway calls tested on 2026-12-22 took 3.63 to 6.68 seconds; validation failures answered in 0.39 to 0.43 seconds. A request runs for at most 60 seconds and returns what it has by then.
- The feed carries no salary field and no separate visa-sponsorship flag; employers sometimes state those details inside the `description` text.
- No Arbeitnow account, login, cookie, proxy or Arbeitnow API key is needed. Send your `x-rapidapi-key` and `x-rapidapi-host: arbeitnow-eu-jobs-scraper.p.rapidapi.com` to `POST /`.

## Limits

- Up to 20 rows per request through this RapidAPI endpoint. The published schema accepts `maxResults` 1 to 20 with default 20; `{"maxResults": 25, "maxPages": 1}` and `{"maxResults": 500, "maxPages": 1}` returned HTTP 201 with 20 rows on 2026-12-22.
- `maxPages` accepts 1 to 20 with default 5; each feed page holds up to 300 jobs. There is no keyword search; `tags` is an exact tag-name filter, not free-text search.
- `description` is capped at 1,500 characters and can end mid-word. The feed carries no salary field and no separate visa-sponsorship flag.
- If no job matches, the endpoint returns one `status: "no_results"` row with HTTP 201; that row is not a job record.
- A request body the API cannot read answers HTTP 400 with a message naming the field, for example `Input is not valid: Field input.maxResults must be integer` or `Input is not valid: Field input.maxPages must be <= 20`.
- A request runs for at most 60 seconds and returns what it has by then.
- Arbeitnow's API terms ask users to link back to Arbeitnow.com and say permission is revocable. Every row keeps the canonical `url`; this listing is independent and not affiliated with or endorsed by Arbeitnow.

## Plans and quotas

| Plan | Price | Monthly requests | Limit | Price per request |
|---|---:|---:|---|---:|
| BASIC | Free | 10 | hard cap | $0 |
| PRO | $4.99 | 1,500 | soft limit | $0.003327 |
| ULTRA | $29.99 | 12,000 | soft limit | $0.002499 |
| MEGA | $99.99 | 50,000 | soft limit | $0.002 |

Read the live plans on the [Pricing tab](https://rapidapi.com/benthepythondev0/api/arbeitnow-eu-jobs-scraper/pricing). Subscribe to a plan there, then send your `x-rapidapi-key` with `x-rapidapi-host: arbeitnow-eu-jobs-scraper.p.rapidapi.com` and a JSON body such as `{"tags": ["Business Operations"], "maxResults": 2, "maxPages": 1}` to `POST /`. The same key, host and route work on every plan. Paid plans use a soft limit and are billed per request over quota. There is no external checkout.

## FAQ

**What is the Arbeitnow EU Jobs Scraper?** It returns current jobs from Arbeitnow's public job-board API as a JSON array. Send `POST /` with optional filters and `maxResults`; each row has 9 fields: `slug`, `title`, `company_name`, `location`, `remote`, `tags`, `description`, `url` and `created_at`.

**Do I need an Arbeitnow account, login, cookies or a proxy?** No. You need only a RapidAPI subscription and your `x-rapidapi-key` for this listing. The API reads Arbeitnow's public job-board API at `https://www.arbeitnow.com/api/job-board-api` without an Arbeitnow login, cookie, API key or proxy of your own.

**Which jobs does it return?** The newest jobs on Arbeitnow's job feed, newest first. The feed covers Germany, DACH, Europe and remote tech roles, including English and German postings.

**Can I filter by tag, company, city or remote?** Yes. `tags` matches exact tag names case-insensitively (any match), `company` and `location` use case-insensitive substring matches, and `remoteOnly: true` keeps only jobs where `remote` is true. For example `{"tags": ["Engineering"], "maxResults": 5, "maxPages": 1}` returned 5 rows in 4.46 seconds on 2026-12-22.

**How many jobs can I get in one request?** Up to 20 rows through this RapidAPI endpoint. `maxResults` defaults to 20 and accepts 1 to 20; `maxResults` 25 and 500 also returned 20 rows. Use `maxPages` (1 to 20, default 5) to read deeper feed pages; each page holds up to 300 jobs.

**How are dates formatted?** `created_at` is a Unix timestamp in seconds in UTC. Tested `1797969663` is `2026-12-22T20:01:03+00:00`.

**Does it include salary or visa sponsorship?** No. Arbeitnow's public feed carries no salary field and no separate visa-sponsorship flag, so the API does not invent one. Employers sometimes state salary, sponsorship or relocation details inside the `description`; search that text when you need those details.

**What happens when the input is empty or invalid?** An empty body `{}` returns HTTP 201 with 20 rows (38,208 bytes) using the default `maxResults` 20. `{"maxResults": 0}` returns HTTP 400 with `Input is not valid: Field input.maxResults must be >= 1`; `{"maxPages": 25}` returns HTTP 400 with `Input is not valid: Field input.maxPages must be <= 20`. No match returns one `status: "no_results"` row, not an error.

**Is there a free plan and how do I upgrade?** Free BASIC has 10 requests a month with a hard cap. Paid plans are PRO $4.99 for 1,500 requests a month, ULTRA $29.99 for 12,000 and MEGA $99.99 for 50,000; paid plans use a soft limit and are billed per request over quota. Subscribe or upgrade on the [Pricing tab](https://rapidapi.com/benthepythondev0/api/arbeitnow-eu-jobs-scraper/pricing); the same `x-rapidapi-key`, host and `POST /` route work on every plan.

**Is scraping Arbeitnow allowed?** This API reads Arbeitnow's public job-board API that anyone can open without an account and returns job postings with the canonical Arbeitnow job URL on each row. Arbeitnow's API terms ask users to link back to Arbeitnow.com and say permission is revocable. Link back to arbeitnow.com and keep the job `url` on every row you show to others, check Arbeitnow's terms and the law of your country before republishing, and verify details on the job page before you act on them. This listing is independent and not affiliated with or endorsed by Arbeitnow.

## Scope note

Tested facts on this page were checked through the RapidAPI gateway on 2026-12-22 with the provider's key and probe header `X-IE-Probe: 1` (13 gateway calls in the SEO/AEO audit), and the listed request bodies, row counts, byte sizes, field names and error messages match those measured responses. Earned-link gap for AEO only: no third-party editorial source or directory review cites `https://rapidapi.com/benthepythondev0/api/arbeitnow-eu-jobs-scraper` as of 2026-12-22; this owned Markdown twin is the only AEO description of the listing. No outreach, purchases, account changes or submissions were made. This listing is independent and not affiliated with or endorsed by Arbeitnow or RapidAPI.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
