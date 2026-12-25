# USAspending Contracts Intelligence

> Extract $600B+ federal contracts, grants & spending with AI opportunity analysis Up to 20 results per request, as JSON.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/usaspending-contracts-intelligence
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Artificial Intelligence/Machine Learning
- **API host:** usaspending-contracts-intelligence.p.rapidapi.com
- **Subscriptions:** 1 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 1,500 | $0.003327 | soft limit, billed per request |
| ULTRA | $29.99 | 11,534 | $0.0026 | soft limit, billed per request |
| MEGA | $99.99 | 38,457 | $0.0026 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | USAspending Contracts Intelligence |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://usaspending-contracts-intelligence.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: usaspending-contracts-intelligence.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Tested request and response (2026-12-22)

One `POST /` request to `usaspending-contracts-intelligence.p.rapidapi.com` returns a JSON array of federal awards or recipients. The JSON body accepts `mode` (`awards` or `recipients`), the 17 request fields below and `maxResults` (integer 1 to 20, default 20 on this RapidAPI endpoint). No USAspending.gov account, login, cookie, API key or proxy is needed on your side; only your RapidAPI key.

```bash
curl --request POST --url https://usaspending-contracts-intelligence.p.rapidapi.com/ \
  --header 'Content-Type: application/json' \
  --header 'x-rapidapi-host: usaspending-contracts-intelligence.p.rapidapi.com' \
  --header 'x-rapidapi-key: YOUR_KEY' \
  --data '{"mode": "awards", "keywords": ["software"], "awardType": "contract", "dateFrom": "2024-01-01", "maxResults": 5, "delaySeconds": 0.3, "sortField": "Award Amount", "sortOrder": "desc"}'
```

Tested through the RapidAPI gateway on 2026-12-22 with that body: HTTP 201 in 9.21 seconds, 5 rows (9,783 bytes) and 30 fields in each row. The first row was award `GSFC0198106DNAS526555` for `2562407420` USD from NASA to the Association of Universities for Research in Astronomy, with `opportunity_score` 60 and label `Promising`. An empty body `{}` answered HTTP 201 in 12.68 seconds with 20 rows (25,778 bytes) using the defaults `mode` awards, `awardType` all, `sortField` Award Amount, `sortOrder` desc, `maxResults` 20 on this RapidAPI endpoint and `delaySeconds` 0.3. `{"mode": "recipients", "keyword": "Microsoft"}` answered HTTP 201 in 6.71 seconds with 13 rows (4,890 bytes) and 15 fields in each row. A valid query with no matches answered HTTP 201 with `[]` (2 bytes in 5.41 seconds), and `maxResults` 25 and 100 both answered HTTP 201 with 20 rows (36,103 bytes). A re-check on 2026-12-22 returned HTTP 201 with the same 5-row 30-field shape, 20 rows for `maxResults` 25 and 13 rows of 15 fields for `recipients`.

### Award fields

Every `awards` row contains these 30 fields:

| Field | Type | Description | Example |
|---|---|---|---|
| `award_id` | string | Federal award identifier from USAspending | `GSFC0198106DNAS526555` |
| `internal_id` | integer or null | USAspending internal numeric identifier | `133570219` |
| `generated_internal_id` | string or null | USAspending generated award key; the award page is `https://www.usaspending.gov/award/<generated_internal_id>` | `CONT_AWD_GSFC0198106DNAS526555_8000_-NONE-_-NONE-` |
| `recipient_name` | string | Recipient or contractor name | `ASSOCIATION OF UNIVERSITIES FOR RESEARCH IN ASTRONOMY, INC.` |
| `award_amount` | number | Award amount in USD as a JSON number, not cents or thousands | `2562407420` (`$2.56B`); decimals appear such as `1590136261.87` |
| `total_obligation` | number or null | Total obligation in USD when USAspending provides it | `null` in the tested rows |
| `awarding_agency` | string | Awarding agency name | `National Aeronautics and Space Administration` |
| `awarding_agency_id` | integer or null | USAspending awarding agency id | `862` |
| `funding_agency` | string or null | Funding agency name | `National Aeronautics and Space Administration` |
| `description` | string | Award description text | `THE PRIMARY ACTIVITIES COVERED BY THIS EFFORT INCLUDE...` |
| `award_type` | string | Award type echoed from the requested `awardType` (`contract`, `grant`, `loan`, `direct_payment`, `other`, or `all` when omitted) | `contract` |
| `award_type_code` | string or null | Award type code; `null` in the current build | `null` |
| `start_date` | string or null | Award start date (`YYYY-MM-DD`) | `1987-09-15` |
| `end_date` | string or null | Award end date (`YYYY-MM-DD`) | `2027-11-26` |
| `period_of_performance_start` | string or null | Period of performance start (`YYYY-MM-DD`) | `1987-09-15` |
| `period_of_performance_end` | string or null | Period of performance end (`YYYY-MM-DD`) | `2027-11-26` |
| `recipient_state` | string or null | Recipient 2-letter state code | `MD` |
| `recipient_city` | string or null | Recipient city | `BALTIMORE` |
| `recipient_country` | string or null | Recipient country name | `UNITED STATES` |
| `place_of_performance_state` | string or null | Primary place of performance 2-letter state code | `MD` |
| `place_of_performance_city` | string or null | Primary place of performance city | `BALTIMORE` |
| `recipient_uei` | string or null | Recipient Unique Entity Identifier (UEI) | `W1NBN156CYF9` |
| `recipient_duns` | string or null | Recipient DUNS number when provided | `null` |
| `naics_code` | string or null | 6-digit NAICS industry code | `333314` |
| `naics_description` | string or null | NAICS industry description | `OPTICAL INSTRUMENT AND LENS MANUFACTURING` |
| `psc_code` | string or null | Product or Service Code | `AR21` |
| `psc_description` | string or null | Product or Service Code description | `R&D- SPACE: SCIENCE/APPLICATIONS (BASIC RESEARCH)` |
| `opportunity_score` | integer | Opportunity score from 0 to 100 | `60` |
| `opportunity_label` | string | `High Value` (80 to 100), `Promising` (60 to 79), `Moderate` (40 to 59), `Low Value` (20 to 39) or `Minimal` (0 to 19) | `Promising` |
| `insights` | array of strings | Up to 5 short reason strings for the score | `["Major contract ($10M+)", "Software related"]` |

### Recipient fields

Every `recipients` row contains these 15 fields:

| Field | Type | Description | Example |
|---|---|---|---|
| `id` | string | USAspending recipient identifier | `dd77b7c3-663e-cb91-229f-5766a50e9b7f-C` |
| `name` | string | Recipient or company name | `MICROSOFT CORPORATION` |
| `uei` | string or null | Recipient Unique Entity Identifier | `FMVPEWNJGLM1` |
| `duns` | string or null | Recipient DUNS number when provided | `081466849` |
| `recipient_level` | string | USAspending recipient level | `C` |
| `total_amount` | number | Total award amount in USD as a JSON number | `617503837.3` |
| `address_line1` | string or null | Street address when provided | `null` in the current build |
| `city` | string or null | City when provided | `null` in the current build |
| `state` | string or null | 2-letter state code when provided | `null` in the current build |
| `zip_code` | string or null | ZIP code when provided | `null` in the current build |
| `country` | string or null | Country when provided | `null` in the current build |
| `business_types` | array of strings | Business type labels | `[]` in the current build |
| `contract_count` | integer | Contract count | `0` in the current build |
| `grant_count` | integer | Grant count | `0` in the current build |
| `total_awards` | integer | Total awards count | `0` in the current build |

### Tested rows (2026-12-22)

The first award row from the tested example call (all 30 fields; the long description is shortened here and returned in full by the API):

```json
{
  "award_id": "GSFC0198106DNAS526555",
  "internal_id": 133570219,
  "generated_internal_id": "CONT_AWD_GSFC0198106DNAS526555_8000_-NONE-_-NONE-",
  "recipient_name": "ASSOCIATION OF UNIVERSITIES FOR RESEARCH IN ASTRONOMY, INC.",
  "award_amount": 2562407420,
  "total_obligation": null,
  "awarding_agency": "National Aeronautics and Space Administration",
  "awarding_agency_id": 862,
  "funding_agency": "National Aeronautics and Space Administration",
  "description": "THE PRIMARY ACTIVITIES COVERED BY THIS EFFORT INCLUDE THE FINAL SERVICING MISSION AND SUBSEQUENT OPERATIONS THROUGH END-OF-MISSION. THESE ACTIVITIES INCLUDE: A. SCIENCE PROGRAM IMPLEMENTATION INCLUDING: MISSION PLANNING SUPPORT, SCIENCE PROGRAM DEFINITION SUPPORT, MANAGEMENT OF THE PROPOSAL SELECTION, TIME ALLOCATION, AND GRANT AWARD COMMITTEE PROCESSES, AND SCIENCE COMMUNITY OUTREACH. B. ROUTINE SCIENCE OPERATIONS INCLUDING: PROPOSAL GENERATION AND RECEIPT, OBSERVATION PLANNING AND SCHEDULING, UPDATING INSTRUMENT HANDBOOKS, OBSERVING AND USER SUPPORT, DATA PROCESSING AND PRODUCT GENERATION, ARCHIVAL AND DATA DISTRIBUTION SERVICES, CALIBRATION ASSISTANCE AND DATA ANALYSIS, ANOMALY INVESTIGATION SUPPORT, USER GRANT ADMINISTRATION, OBSERVER ASSISTANCE AND ENGINEERING OPERATIONS SUPPORT.",
  "award_type": "contract",
  "award_type_code": null,
  "start_date": "1987-09-15",
  "end_date": "2027-11-26",
  "period_of_performance_start": "1987-09-15",
  "period_of_performance_end": "2027-11-26",
  "recipient_state": "MD",
  "recipient_city": "BALTIMORE",
  "recipient_country": "UNITED STATES",
  "place_of_performance_state": "MD",
  "place_of_performance_city": "BALTIMORE",
  "recipient_uei": "W1NBN156CYF9",
  "recipient_duns": null,
  "naics_code": "333314",
  "naics_description": "OPTICAL INSTRUMENT AND LENS MANUFACTURING",
  "psc_code": "AR21",
  "psc_description": "R&D- SPACE: SCIENCE/APPLICATIONS (BASIC RESEARCH)",
  "opportunity_score": 60,
  "opportunity_label": "Promising",
  "insights": [
    "Major contract ($10M+)",
    "Software related"
  ]
}
```

One recipient row from `{"mode": "recipients", "keyword": "Microsoft"}` (all 15 fields):

```json
{
  "id": "dd77b7c3-663e-cb91-229f-5766a50e9b7f-C",
  "name": "MICROSOFT CORPORATION",
  "uei": "FMVPEWNJGLM1",
  "duns": "081466849",
  "recipient_level": "C",
  "total_amount": 617503837.3,
  "address_line1": null,
  "city": null,
  "state": null,
  "zip_code": null,
  "country": null,
  "business_types": [],
  "contract_count": 0,
  "grant_count": 0,
  "total_awards": 0
}
```

## Request

`POST /` with a JSON body. Every field is optional; an empty body `{}` returned HTTP 201 with 20 rows in `awards` mode with defaults on 2026-12-22.

| Field | Type | Default | What it does |
|---|---|---|---|
| `mode` | string | `awards` | `awards` (contracts, grants and other awards) or `recipients` (companies). Other values return HTTP 400 `invalid-input`. |
| `keywords` | array of strings | `[]` | Award search keywords, for example `["software"]` or `["cybersecurity"]`. Applies in `awards` mode only. |
| `keyword` | string | none | Company name to look up in `recipients` mode, for example `Microsoft`. Ignored in `awards` mode: adding `"keyword": "Microsoft"` returned the same 5 rows (tested 2026-12-22). Required in `recipients` mode; missing returns HTTP 400 `run-failed`. |
| `awardType` | string | `all` | `all`, `contract`, `grant`, `loan`, `direct_payment` or `other`. `all` queries the contract award type codes only; choose `grant`, `loan`, `direct_payment` or `other` for other award types. Other values return HTTP 400 `invalid-input`. |
| `agency` | string | none | Awarding agency name, for example `Department of Defense`. |
| `recipient` | string | none | Filter by recipient or contractor name. |
| `state` | string | none | Recipient state as 2 uppercase letters matching `^[A-Z]{2}$`, for example `CA`, `TX` or `NY`. Lowercase `tx` returns HTTP 400 `invalid-input`. |
| `dateFrom` / `dateTo` | string | none | Dates in `YYYY-MM-DD` format matching `^\d{4}-\d{2}-\d{2}$`; data starts 2007-10-01. When either date is set, a missing `dateFrom` defaults to 2007-10-01 and a missing `dateTo` defaults to today. An invalid `dateFrom` returns HTTP 400 `invalid-input`. |
| `minAmount` / `maxAmount` | number | none | Award amount range in USD, minimum 0. |
| `naicsCodes` | array of strings | `[]` | NAICS industry codes, for example `["511210"]`. |
| `pscCodes` | array of strings | `[]` | Product or Service Codes. |
| `sortField` | string | `Award Amount` | `Award Amount`, `Start Date`, `End Date` or `Recipient Name`. Other values return HTTP 400 `invalid-input`. |
| `sortOrder` | string | `desc` | `desc` or `asc`. |
| `maxResults` | integer | `20` on this RapidAPI endpoint | Published schema range 1 to 20. `{}` returned 20 rows; `maxResults` 25 and 100 returned 20 rows each. `maxResults` 0 returns HTTP 400 `invalid-input`. |
| `delaySeconds` | number | `0.3` | Delay between upstream USAspending requests in seconds, 0.1 to 5.0. `delaySeconds` 0.05 returns HTTP 400 `invalid-input`. |

## Units and edge cases

- `award_amount` and `total_amount` are U.S. dollars (USD) as JSON numbers, not cents or thousands. `award_id` `GSFC0198106DNAS526555` returned `award_amount` `2562407420` (`$2.56B`); decimal amounts appear in live rows, such as `1590136261.87` and `51274764117.03`.
- `opportunity_score` is an integer from 0 to 100. `opportunity_label` thresholds in the current build are `High Value` 80 to 100, `Promising` 60 to 79, `Moderate` 40 to 59, `Low Value` 20 to 39 and `Minimal` 0 to 19. `insights` is an array of up to 5 short reason strings. The score is a deterministic heuristic over award amount, keywords, agency and awardType, not a prediction.
- Dates are `YYYY-MM-DD` strings. `recipient_state` and `place_of_performance_state` are 2-letter uppercase codes; lowercase input `tx` returns HTTP 400. `naics_code` is a 6-digit NAICS code and `psc_code` is a Product or Service Code. `generated_internal_id` maps to `https://www.usaspending.gov/award/<generated_internal_id>`.
- `award_type` matched the requested `awardType` in the tested calls: `contract` when `awardType` was `contract`, and `all` when `awardType` was omitted and defaulted. `award_type_code` is `null` in the current build. `total_obligation` can be `null`; location, NAICS and PSC fields can be `null` when USAspending omits them.
- `keyword` applies to `recipients` mode only. In `awards` mode, `{"mode": "awards", "keywords": ["software"], "keyword": "Microsoft", "awardType": "contract", "dateFrom": "2024-01-01", "maxResults": 5}` answered HTTP 201 in 4.64 seconds with 5 rows (9,783 bytes) and the same first row as the request without `keyword`.
- `mode: "recipients"` needs a non-empty `keyword`. `{"mode": "recipients"}` answered HTTP 400 in 2.88 seconds with `{"error":{"type":"run-failed","message":"Actor run did not succeed (run ID: ..., status: FAILED)."}}`; the 15-field recipient row has `address_line1`, `city`, `state`, `zip_code` and `country` as `null`, `business_types` `[]`, and `contract_count`, `grant_count` and `total_awards` `0` in the current build.
- A valid query with no matches returns HTTP 201 with `[]` (2 bytes in 5.41 seconds), not HTTP 400.
- Invalid field values return HTTP 400 with `error.type` `invalid-input` and a message naming the field: `maxResults` 0 gives `Input is not valid: Field input.maxResults must be >= 1`; `awardType` `bogus` gives `Input is not valid: Field input.awardType must be equal to one of the allowed values: "all", "contract", "grant", "loan", "direct_payment", "other"`; `dateFrom` `not-a-date` gives `Input is not valid: Field input.dateFrom must match pattern "^\\d{4}-\\d{2}-\\d{2}$"`; `delaySeconds` 0.05 gives `Input is not valid: Field input.delaySeconds must be >= 0.1`; `state` `tx` gives `Input is not valid: Field input.state must match pattern "^[A-Z]{2}$"`; `sortField` `Bogus` gives `Input is not valid: Field input.sortField must be equal to one of the allowed values: "Award Amount", "Start Date", "End Date", "Recipient Name"`; and `mode` `bogus` gives `Input is not valid: Field input.mode must be equal to one of the allowed values: "awards", "recipients"`.
- Malformed JSON `{not json` returns HTTP 400 in 0.07 seconds with the plain-text body `The payload doesn't match the content-type header`.
- Successful gateway calls tested on 2026-12-22 took 3.05 to 13.06 seconds (8 successful calls); validation failures took 0.41 to 0.52 seconds and a missing recipient keyword 2.88 seconds. The API returns award history from USAspending.gov, not open opportunities from SAM.gov and not sub-awards.

## Limits

- Up to 20 rows per request through this RapidAPI endpoint. The published schema shows `maxResults` 1 to 20 with default 20; live requests with `maxResults` 25 and 100 returned HTTP 201 with 20 rows. Send another request with other input for more.
- `awardType: "all"` queries the contract award type codes only. Choose `grant`, `loan`, `direct_payment` or `other` for the other award types.
- `mode: "recipients"` requires a non-empty `keyword`; missing keyword returns HTTP 400 `run-failed`.
- Invalid field values return HTTP 400 `invalid-input` naming the field; malformed JSON returns HTTP 400 with the plain-text body `The payload doesn't match the content-type header`.
- A query with no matches returns HTTP 201 with `[]`.
- No offset, cursor or page input. For more than 20 rows, narrow the filters or call the public USAspending.gov API directly.
- The API returns award history from USAspending.gov, not open opportunities from SAM.gov and not sub-awards.

## Plans and quotas

| Plan | Price | Monthly requests | Limit | Price per request |
|---|---:|---:|---|---:|
| BASIC | Free | 10 | hard cap | $0 |
| PRO | $4.99 | 1,500 | soft limit | $0.003327 |
| ULTRA | $29.99 | 11,534 | soft limit | $0.0026 |
| MEGA | $99.99 | 38,457 | soft limit | $0.0026 |

Read the live plans on the [Pricing tab](https://rapidapi.com/benthepythondev0/api/usaspending-contracts-intelligence/pricing). Subscribe to a plan there, then send your `x-rapidapi-key` with `x-rapidapi-host: usaspending-contracts-intelligence.p.rapidapi.com` and a JSON body such as `{"mode": "awards", "keywords": ["software"], "maxResults": 5}` to `POST /`. The same key and host work on every plan. Paid plans use a soft limit and are billed per request over quota. There is no external checkout.

## FAQ

**What is the USAspending Contracts Intelligence API?** It returns flat JSON rows of federal awards and recipients from USAspending.gov. `awards` mode returns 30 fields per award including award_id, recipient_name, award_amount in USD, awarding_agency, description, dates, location, UEI, NAICS and PSC codes, plus a 0 to 100 opportunity_score, opportunity_label and insights. `recipients` mode returns 15 fields per company including name, UEI, recipient_level and total_amount in USD.

**What is the tested example request and what does it return?** `{"mode": "awards", "keywords": ["software"], "awardType": "contract", "dateFrom": "2024-01-01", "maxResults": 5, "delaySeconds": 0.3, "sortField": "Award Amount", "sortOrder": "desc"}` answered HTTP 201 in 9.21 seconds on 2026-12-22 with 5 rows (9,783 bytes). The first row was award `GSFC0198106DNAS526555` for 2562407420 USD (`$2.56B`) from NASA to the Association of Universities for Research in Astronomy, with opportunity_score 60 and label Promising.

**What happens with an empty body `{}`?** It answered HTTP 201 in 12.68 seconds with 20 rows (25,778 bytes) using the defaults: `mode` awards, `awardType` all, `sortField` Award Amount, `sortOrder` desc, `maxResults` 20 on this RapidAPI endpoint and `delaySeconds` 0.3. The first row was award `HT940216C0001` for 51274764117.03 USD from the Department of Defense to HUMANA GOVERNMENT BUSINESS INC.

**Does it need a USAspending.gov account, login or API key?** No. It reads the public USAspending.gov API at `https://api.usaspending.gov/api/v2`; you need only a RapidAPI subscription and your `x-rapidapi-key` for this listing. No USAspending login, cookie, API key or proxy is required.

**How many rows can I get in one request?** Up to 20 rows through this RapidAPI endpoint. The published schema shows `maxResults` 1 to 20 with default 20; live requests with `maxResults` 25 and 100 returned HTTP 201 with 20 rows on 2026-12-22. There is no offset, cursor or page input; narrow the filters or call the public USAspending.gov API directly for more.

**Why does `award_type` say "all" or "contract"?** The output field matched the requested `awardType` in the tested calls. When `awardType` is omitted it defaults to `all` and `award_type` came back `all`; with `awardType: "contract"` it came back `contract`. `award_type_code` is null in the current build. `awardType: "all"` queries the contract award type codes; choose `grant`, `loan`, `direct_payment` or `other` for other award types.

**What happens when the input is invalid?** Invalid field values return HTTP 400 with `error.type` `invalid-input` and a message naming the field, for example `Input is not valid: Field input.maxResults must be >= 1`, `Input is not valid: Field input.delaySeconds must be >= 0.1` or `Input is not valid: Field input.state must match pattern "^[A-Z]{2}$"`. Malformed JSON returns HTTP 400 with the plain-text body `The payload doesn't match the content-type header`. A missing `keyword` in `recipients` mode returns HTTP 400 `run-failed`. A valid query with no matches returns HTTP 201 `[]`.

**Is there a free plan and how do I upgrade?** Free BASIC has 10 requests a month with a hard cap. Paid plans are PRO $4.99 for 1,500 requests a month, ULTRA $29.99 for 11,534 and MEGA $99.99 for 38,457; paid plans use a soft limit and are billed per request over quota. Subscribe or upgrade on the [Pricing tab](https://rapidapi.com/benthepythondev0/api/usaspending-contracts-intelligence/pricing); the same `x-rapidapi-key`, host and `POST /` route work on every plan.

**Is this an official USAspending.gov product?** No. This is an independent RapidAPI listing that reads the public USAspending.gov API. It is not affiliated with or endorsed by USAspending.gov or the U.S. Department of the Treasury. Verify consequential figures against USAspending.gov.

## Scope note

Tested facts on this page were checked through the RapidAPI gateway on 2026-12-22 with the provider's key and probe header `X-IE-Probe: 1`, using 17 calls in the SEO/AEO audit and 3 re-check calls. The API returns award history from USAspending.gov, not open opportunities from SAM.gov and not sub-awards. This listing is independent and not affiliated with, endorsed by, or sponsored by USAspending.gov or the U.S. Department of the Treasury.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
