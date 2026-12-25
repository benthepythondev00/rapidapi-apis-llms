# Adobe Stock Keyword Gap Scraper

> Adobe Stock keyword research API for contributors: send one search term and get a decision-ready gap report. Each report returns total catalog supply, AI against non-AI catalog share, real download demand from the top sellers, a 0 to 100 opportunity score with the breakdown that produced it, a six-format supply gap (photo, illustration, vector, video, template, 3D), 12-month page-1 freshness, creator concentration, the top-10 buyer-ordered keywords, and live long-tail sub-niche probes. One keyword report per request, as JSON.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/bayt-jobs-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Advertising
- **API host:** bayt-jobs-scraper.p.rapidapi.com
- **Subscriptions:** 2 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-07
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $4.99 | 100 | $0.0499 | soft limit, billed per request |
| ULTRA | $29.99 | 700 | $0.042843 | soft limit, billed per request |
| MEGA | $99.99 | 2,400 | $0.041662 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Keyword gap report |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://bayt-jobs-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: bayt-jobs-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Tested request and response (2026-12-22)

The listing keeps the legacy slug `bayt-jobs-scraper` and serves the Adobe Stock Keyword Gap Scraper. One `POST /` request returns one keyword research report as a JSON array with at most one object. Subscribe to a plan on the canonical listing, then use your RapidAPI key:

```bash
curl --request POST --url https://bayt-jobs-scraper.p.rapidapi.com/ \
  --header 'Content-Type: application/json' \
  --header 'x-rapidapi-host: bayt-jobs-scraper.p.rapidapi.com' \
  --header 'x-rapidapi-key: YOUR_KEY' \
  --data '{"keywords": ["heat pump"], "sampleSize": 30, "maxSubNicheProbes": 2}'
```

Tested through the RapidAPI gateway on 2026-12-22 with that body: HTTP 201 in 10.2 seconds, 1 row, 9,261 bytes and 14 top-level fields. `opportunityScore` was 59 (`moderate_opportunity`), `totalSupply` 111,085, `demand.medianDownloads` 1,202.5 among 30 sampled top sellers, `demand.maxDownloads` 2,156, `supply.aiCatalogSharePct` 42.6, and `supply.underservedFormats` were 3d, template and video. Re-tested after the OpenAPI respec on 2026-12-22: HTTP 201, 1 row and the same 14 fields. No Adobe Stock account, login, cookie or proxy is needed. Send one keyword per request; a request runs for at most 90 seconds.

## Response fields

A JSON array with one object per keyword report (this listing returns at most one object per request). Each object has these 14 top-level fields:

| Field | Type | Example (2026-12-22) |
| --- | --- | --- |
| `keyword` | string | heat pump |
| `mediaTypeFilter` | string | all |
| `opportunityScore` | integer 0 to 100 | 59 |
| `verdict` | string | moderate_opportunity |
| `summary` | string | Opportunity 59/100 (moderate opportunity): 111,085 total assets vs median 1,202 downloads among top 30 sellers (max 2,156). |
| `totalSupply` | integer asset count | 111085 |
| `demand` | object | sampledTopSellers, maxDownloads, p75Downloads, medianDownloads, meanDownloads, totalTopDownloads, demandScore |
| `supply` | object | totalAssets, aiAssets, nonAiAssets, aiCatalogSharePct, nonAiCatalogSharePct, supplyScore, byFormat, underservedFormats |
| `pageOne` | object | sampledAssets, aiSharePct, nonAiSharePct, premiumSharePct, editorialSharePct, releaseRatePct, freshLast6MonthsPct, freshLast12MonthsPct, newestUpload, oldestPageOneUpload, uniqueCreators, topCreatorSharePct, top5CreatorsSharePct, topCreators, orientationMixPct, dominantCategories |
| `keywordIntelligence` | object | recommendedFirst10Keywords, topSellerKeywords, underusedHighDemandKeywords, topSellerTitles |
| `subNicheGaps` | array | subKeyword, totalSupply, topDownloads, medianTopDownloads, aiSampleSharePct, opportunityScore, verdict, searchUrl |
| `scoreBreakdown` | object | demandScore 87, supplyScore 41, freshnessScore 20, creatorOpennessScore 70, nonAiGapBonus 2 |
| `searchUrl` | string | https://stock.adobe.com/search?k=heat+pump |
| `scrapedAt` | string | 2026-12-22T02:50:26+00:00 |

## Units and edge cases

- The response is a JSON array with one object per keyword report. Through this listing a request returns at most 1 row and runs for at most 90 seconds; send one keyword per request. `scrapedAt` is an ISO 8601 UTC timestamp with `+00:00`.
- `opportunityScore` is an integer from 0 to 100. Verdict bands: `strong_gap` 70 to 100, `moderate_opportunity` 52 to 69, `competitive` 36 to 51, `saturated` 0 to 35, and `unproven_demand` when the top sellers show no verified downloads. `scoreBreakdown` uses demand 35%, supply 30%, freshness 20%, creator openness 15%, plus a non-AI gap bonus of 0 to 10 points; the tested row summed to 59.
- `totalSupply`, `supply.totalAssets`, `supply.aiAssets`, `supply.nonAiAssets` and every `supply.byFormat` value are asset counts, not percentages. On 2026-12-22, `heat pump` had 111,085 assets: 64,360 photo, 19,601 illustration, 18,699 vector, 8,030 video, 12 template and 0 3D.
- `supply.aiCatalogSharePct`, `supply.nonAiCatalogSharePct`, `pageOne.aiSharePct`, `pageOne.freshLast12MonthsPct`, `pageOne.top5CreatorsSharePct` and the other `*Pct` fields are percentages from 0 to 100, not fractions: `aiCatalogSharePct` 42.6 means 42.6% of the catalog. `orientationMixPct` sums to about 100. On the tested row, AI held 42.6% of total supply and 23.3% of page 1; 10.0% of page 1 uploaded in the last 12 months; the top five creators held 30.0% of page 1.
- `demand.medianDownloads`, `p75Downloads`, `meanDownloads`, `maxDownloads` and `totalTopDownloads` are download counts from the top-downloaded sellers sampled (`sampledTopSellers` 30 in the tested call). `medianDownloads` can carry a decimal (1,202.5); `demandScore` is 0 to 100. `topDownloads` and `medianTopDownloads` in `subNicheGaps` use the same download-count unit.
- `keywordIntelligence.recommendedFirst10Keywords` is an ordered list of up to 10 keywords; `topSellerKeywords` and `underusedHighDemandKeywords` carry seller counts, top-10 slot counts, relevance counts and a `demandLift` ratio (for example `boiler` had `demandLift` 12, meaning 12x the baseline). `topSellerTitles` are asset title snippets, not asset URLs.
- `subNicheGaps` had two live probes for the tested `maxSubNicheProbes` 2: `heat pump house` (34,522 assets, median 1,242 downloads, AI sample share 6.7%, score 66) and `heat pump energy` (64,698 assets, median 1,275 downloads, AI sample share 6.7%, score 65). `maxSubNicheProbes` accepts 0 to 5.
- `sampleSize` accepts 20 to 100 (tested with 30); `contentTypes` accepts `photo`, `illustration`, `vector`, `video`, `template` and `3d`; `locale` accepts `en_US`, `de_DE`, `fr_FR`, `es_ES`, `it_IT`, `pt_BR`, `ja_JP`, `ko_KR` and `nl_NL`.
- Invalid input returns HTTP 400 with `error.type` `invalid-input` and a message naming the field. Tested on 2026-12-22: `{"keywords": ["heat pump"], "sampleSize": 19}` returned `Input is not valid: Field input.sampleSize must be >= 20`; `sampleSize` 101 returned `Input is not valid: Field input.sampleSize must be <= 100`; `maxSubNicheProbes` 6 returned `Input is not valid: Field input.maxSubNicheProbes must be <= 5`; `locale` `xx_XX` returned `Input is not valid: Field input.locale must be equal to one of the allowed values: "en_US", "de_DE", "fr_FR", "es_ES", "it_IT", "pt_BR", "ja_JP", "ko_KR", "nl_NL"`; `keywords` `"heat pump"` returned `Input is not valid: Field input.keywords must be array`; `contentTypes` `["audio"]` returned `Input is not valid: Field input.contentTypes.0 must be equal to one of the allowed values: "photo", "illustration", "vector", "video", "template", "3d"`; `sampleSize` `"30"` returned `Input is not valid: Field input.sampleSize must be integer`. Validation failures took 0.42 to 0.64 seconds.
- Malformed JSON `{bad json` returned HTTP 400 in 0.48 seconds with the plain-text body `The payload doesn't match the content-type header` (49 bytes).
- A keyword Adobe Stock cannot load returns no fabricated row; if no keyword succeeds the run fails. The numbers are live catalog and page-1 metadata read at request time, not a cached table, so values change between calls; `scrapedAt` and `searchUrl` let you re-check any report by hand.
- A multi-keyword request was not live-tested to avoid extra report spend; the listing's documented unit is one keyword report per request and the gateway `query.limit` is 1, matching the 1-row cap.
- Free BASIC includes 10 requests a month with a hard cap. Paid plans are PRO $4.99 for 100 reports, ULTRA $29.99 for 700 and MEGA $99.99 for 2,400, all soft limits billed per request, on the [Pricing tab](https://rapidapi.com/benthepythondev0/api/bayt-jobs-scraper/pricing).

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
