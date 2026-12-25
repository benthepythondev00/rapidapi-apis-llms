# Best Buy Products Scraper

> Best Buy API alternative and price change monitor. Up to 20 results per request, as JSON.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/best-buy-products-scraper
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** eCommerce
- **API host:** best-buy-products-scraper.p.rapidapi.com
- **Subscriptions:** 1 (includes the provider's own free subscription)
- **Rating:** 0 / 5 (0 votes)
- **Created:** 2026-10-05
- **Index:** [llms.txt](../llms.txt)

## Pricing

| Plan | Price per month | Requests per month | Price per request | Over-quota billing |
| --- | ---: | ---: | ---: | --- |
| BASIC | Free | 10 | $0 | hard cap |
| PRO | $25 | 5,647 | $0.004427 | soft limit, billed per request |
| ULTRA | $75 | 16,942 | $0.004427 | soft limit, billed per request |
| MEGA | $150 | 33,885 | $0.004427 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Best Buy Products Scraper |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://best-buy-products-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: best-buy-products-scraper.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Tested request and response (2026-12-25)

One `POST /` request to `best-buy-products-scraper.p.rapidapi.com` returns a JSON array of Best Buy product rows, at most 20 per request. The JSON body accepts the 13 request fields below, including `mode` (`search`, `category` or `direct_urls`), `searchQuery`, `categoryUrl`, `productUrls`, `maxProducts` (published schema 1 to 20, default 5, live cap 20) and `includeSpecifications` (default false). No Best Buy account, login, cookie, API key or proxy is needed on your side; only your RapidAPI key.

```bash
curl --request POST --url https://best-buy-products-scraper.p.rapidapi.com/ \
  --header 'Content-Type: application/json' \
  --header 'x-rapidapi-host: best-buy-products-scraper.p.rapidapi.com' \
  --header 'x-rapidapi-key: YOUR_KEY' \
  --data '{"mode": "search", "searchQuery": "laptop", "maxProducts": 20}'
```

Tested through the RapidAPI gateway on 2026-12-25 with that body: HTTP 201 in 6.19 seconds, 20 rows (16,484 bytes) and 19 fields in each row. The first row was SKU `6615878` (`Apple - MacBook Neo 13-inch Laptop`, $699), rating 4.9, 1,968 reviews, `condition` `new` and `scrapedAt` `2026-12-25T19:00:30.509921+00:00`. An empty JSON body `{}` answered HTTP 201 in 5.62 seconds with 5 rows (4,020 bytes) using the defaults `mode` `search`, `searchQuery` `laptop` and `maxProducts` 5. `{"mode": "search", "searchQuery": "laptop", "maxProducts": 25}` (10.81 seconds) and `{"mode": "search", "searchQuery": "laptop", "maxProducts": 1000}` (3.51 seconds) both returned 20 rows (16,484 bytes), so 20 rows is the live cap per request through this gateway.

Filter and mode calls tested on 2026-12-25 through the same gateway:

| Input | Observed response |
| --- | --- |
| `{"mode": "search", "searchQuery": "laptop", "onSaleOnly": true, "maxProducts": 3}` | HTTP 201 in 6.29 seconds, 3 rows (2,372 bytes), 19 fields; all on sale; first SKU 6667474 HP 14 at $249.99 against $349.99 `originalPrice`, `savings` 100, `savingsPercent` 28.6 |
| `{"mode": "search", "searchQuery": "laptop", "openBoxOnly": true, "maxProducts": 3}` | HTTP 201 in 5.34 seconds, 3 rows (2,428 bytes), 19 fields; all `condition` `Fair`, `openBoxCondition` 0 and `/openbox?condition=fair` URLs; first $607.99 against $699 |
| `{"mode": "search", "searchQuery": "laptop", "brands": ["Lenovo"], "minPrice": 500, "maxPrice": 1000, "sortBy": "priceLow", "maxProducts": 3}` | HTTP 201 in 4.97 seconds, 3 rows (2,314 bytes), 19 fields; all Lenovo at $500.99, $501.74 and $501.99 |
| `{"mode": "search", "searchQuery": "laptop", "minRating": 4.5, "maxProducts": 3}` | HTTP 201 in 3.07 seconds, 3 rows (2,415 bytes), 19 fields; ratings 4.9, 4.7 and 4.6 |
| `{"mode": "search", "searchQuery": "laptop", "minPrice": 900, "maxProducts": 2}` | HTTP 201 in 3.37 seconds, 2 rows (1,682 bytes), 19 fields; prices $919 and $1,099 |
| `{"mode": "search", "searchQuery": "laptop", "sortBy": "priceLow", "maxProducts": 3}` | HTTP 201 in 8.34 seconds, 3 rows (2,213 bytes), 19 fields; prices $4.99, $4.99 and $5.99 (accessories in Best Buy search) |
| `{"mode": "search", "searchQuery": "laptop", "maxProducts": 1, "includeSpecifications": true}` | HTTP 201 in 2.93 seconds, 1 row (8,849 bytes), 23 fields; 26 images, 40 specification pairs, 11 features, 330-character description |
| `{"mode": "direct_urls", "productUrls": ["https://www.bestbuy.com/site/apple-macbook-air-13-inch-laptop/6534606.p"], "maxProducts": 1}` | HTTP 201 in 3.36 seconds, 1 row (7,565 bytes), 23 fields; SKU 6534606 Apple MacBook Air 15-inch M2 at $809.99, 30 images, 46 specification pairs, 19 features, 221-character description |
| `{"productUrls": ["https://www.bestbuy.com/site/apple-macbook-air-13-inch-laptop/6534606.p"], "maxProducts": 1}` | HTTP 201 in 2.43 seconds, 1 row (7,565 bytes), 23 fields; same SKU 6534606 detailed row without `mode` |
| `{"mode": "category", "categoryUrl": "https://www.bestbuy.com/site/laptop-computers/all-laptops/pcmcat138500050001.c", "maxProducts": 2}` | HTTP 201 in 5.44 seconds, 2 rows (1,627 bytes), 19 fields; first ASUS Zenbook 14 (SKU 6568759) at $639.99 |
| `{"mode": "search", "searchQuery": "laptop", "maxProducts": 2, "onlyChanges": true, "monitorId": "ie-probe-2026-12-25", "firstRunMode": "seedOnly"}` | HTTP 201 in 3.53 seconds, 2 ordinary rows (1,577 bytes), 19 fields, no `change_type`; monitor fields stripped by the gateway |

### Response fields

Every base row has these 19 fields in this order:

| Field | Type | Description | Example |
|---|---|---|---|
| `skuId` | string | Best Buy SKU as digits in text | `6667474` |
| `title` | string | Product title as displayed | `HP - 14" Laptop - Intel N150 Processor (2025) - 4GB Memory - 128GB Storage - Natural Silver` |
| `brand` | string | Brand name | `HP` |
| `modelNumber` | string | Manufacturer model number | `D0SN5UA#ABA` |
| `price` | number | Current price in USD as an integer or decimal number | `249.99` |
| `originalPrice` | number | Displayed reference price in USD | `349.99` |
| `savings` | number | Amount saved in USD, integer or decimal; `0` when not on sale | `100` |
| `savingsPercent` | number or null | Discount percentage rounded to one decimal; `null` when there is no saving | `28.6` |
| `onSale` | boolean | True only when `savings` is greater than 0 | `true` |
| `rating` | number | Average rating on a 0 to 5 scale; `0` when there are no reviews | `4.4` |
| `reviewCount` | integer | Aggregate review count; individual reviews are not exported | `790` |
| `url` | string | Canonical Best Buy product URL; open-box rows end `/openbox?condition=fair` | `https://www.bestbuy.com/product/hp-14-laptop-intel-n150-processor-2025-4gb-memory-128gb-storage-natural-silver/JJGW3FGFPZ/sku/6667474` |
| `imageUrl` | string | Best Buy product image URL | `https://pisces.bbystatic.com/image2/BestBuy_US/images/products/3bd638b3-4542-4115-8e43-34faa18a2382.jpg` |
| `availability` | null | Null on all 89 tested rows across search, category, direct URL and open-box calls | `null` |
| `isSponsored` | null | Null on all 89 tested rows across search, category, direct URL and open-box calls | `null` |
| `condition` | string | `new` on standard rows; `Fair` on the tested open-box rows | `new` |
| `openBoxCondition` | integer or null | `null` on standard rows; `0` on the tested open-box rows (source code, not converted to a label) | `null` |
| `source` | string | Source marker | `bestbuy` |
| `scrapedAt` | string | ISO 8601 UTC timestamp with microseconds and `+00:00` offset | `2026-12-25T19:01:02.632619+00:00` |

When `includeSpecifications` is true on search or category, or when `mode` is `direct_urls`, each row adds these 4 detail fields for 23 fields total:

| Field | Type | Description | Example or tested size |
|---|---|---|---|
| `images` | array of strings | Product image URLs | 26 URLs on the tested search row; 30 on the tested direct URL row |
| `specifications` | object | Name to value pairs, for example `{"Screen Size": "13 inches", ...}` | 40 pairs on the tested search row; 46 on the direct URL row |
| `features` | array of strings | Feature strings; Best Buy numeric footnote entities can appear | 11 strings on the tested search row; 19 on the direct URL row |
| `description` | string | Product description text; Best Buy HTML entities can appear | 330 characters on the tested search row; 221 on the direct URL row |

### Tested row (2026-12-25)

The first base row returned by the `onSaleOnly` call above:

```json
{
  "skuId": "6667474",
  "title": "HP - 14\" Laptop - Intel N150 Processor (2025) - 4GB Memory - 128GB Storage - Natural Silver",
  "brand": "HP",
  "modelNumber": "D0SN5UA#ABA",
  "price": 249.99,
  "originalPrice": 349.99,
  "savings": 100,
  "savingsPercent": 28.6,
  "onSale": true,
  "rating": 4.4,
  "reviewCount": 790,
  "url": "https://www.bestbuy.com/product/hp-14-laptop-intel-n150-processor-2025-4gb-memory-128gb-storage-natural-silver/JJGW3FGFPZ/sku/6667474",
  "imageUrl": "https://pisces.bbystatic.com/image2/BestBuy_US/images/products/3bd638b3-4542-4115-8e43-34faa18a2382.jpg",
  "availability": null,
  "isSponsored": null,
  "condition": "new",
  "openBoxCondition": null,
  "source": "bestbuy",
  "scrapedAt": "2026-12-25T19:01:02.632619+00:00"
}
```

The tested open-box row from the same day carried `skuId` `6615878`, `price` 607.99, `originalPrice` 699, `savings` 91.01, `savingsPercent` 13, `condition` `Fair`, `openBoxCondition` 0 and a URL ending `/sku/6615878/openbox?condition=fair`.

## Request

`POST /` with a JSON body. All 13 fields are optional; defaults, bounds and tested behavior are below.

| Field | Type | Default | Range or note |
|---|---|---|---|
| `mode` | string | `search` | `search`, `category` or `direct_urls`. An invalid value returns HTTP 400 naming the allowed values. |
| `searchQuery` | string | `laptop` | Search keywords such as `laptop`, `gaming laptop` or `macbook pro`. |
| `categoryUrl` | string | none | Best Buy category page URL such as `https://www.bestbuy.com/site/laptop-computers/all-laptops/pcmcat138500050001.c`, used with `mode: "category"`. |
| `productUrls` | array of strings | none | Up to 50 product URLs (published schema `maxItems` 50). Canonical links, `/sku/6667474` links and legacy `/6534606.p` links work with `mode: "direct_urls"`; sending `productUrls` without `mode` returned the same detailed row on 2026-12-25. |
| `minPrice` | integer | none | Minimum price in USD, 0 to 1,000,000. Inclusive lower bound. |
| `maxPrice` | integer | none | Maximum price in USD, 0 to 1,000,000. Inclusive upper bound. |
| `brands` | array of strings | none | Up to 50 exact brand names, for example `["Lenovo"]`, `["HP"]`, `["Apple"]` or `["ASUS"]`. |
| `minRating` | number | none | 1 to 5. Keeps products rated at or above this value; products with rating 0 do not match. |
| `onSaleOnly` | boolean | `false` | Keep only products with a positive `savings` value. |
| `openBoxOnly` | boolean | `false` | Keep the lowest-priced matching open-box offer per SKU. Tested rows carry `condition` `Fair`, `openBoxCondition` 0 and an `/openbox?condition=fair` URL. |
| `sortBy` | string | `bestMatch` | `bestMatch`, `priceLow`, `priceHigh`, `rating`, `bestSelling` or `newest`. Tested `priceLow` returned ascending prices. |
| `maxProducts` | integer | `5` | Published RapidAPI schema: 1 to 20. Actor input schema: 1 to 1,000. The gateway adds `limit=20`, so a request returns at most 20 rows; values 20, 25 and 1000 all returned 20 rows, and 0 returns HTTP 400. |
| `includeSpecifications` | boolean | `false` | Adds `images`, `specifications`, `features` and `description`. Values can be empty when Best Buy does not supply them. |

`onlyChanges`, `monitorId`, `firstRunMode`, `resetState` and `proxyConfiguration` are Actor inputs, but this RapidAPI gateway removes them from the request body. Send only the fields in the table above; compare `price` and `scrapedAt` between scheduled calls to track changes.

## Units and edge cases

- Every base row has 19 fields in the order listed above; detail rows add `images`, `specifications`, `features` and `description` for 23 fields total.
- Prices and savings are USD numbers, not formatted strings: `price` can be an integer (`699`) or a decimal (`249.99`), and `savings` can be an integer (`100`) or a decimal (`140.99`). `savingsPercent` is a percentage rounded to one decimal (13 to 54.2 across the tested rows) and is `null` when there is no saving.
- `onSale` is `true` only when `savings` is greater than 0. `originalPrice` is Best Buy's displayed reference price and equals `price` on products with no discount.
- `rating` is on a 0 to 5 scale; a product without reviews shows `rating` 0 and `reviewCount` 0 (tested on 3 Lenovo rows in the price-filter call). `reviewCount` is an aggregate count, not a review list.
- `availability` and `isSponsored` are `null` on all 89 tested rows, including search, category, direct URL and open-box calls. Do not depend on them.
- `scrapedAt` is an ISO 8601 timestamp in UTC with microseconds and a `+00:00` offset, for example `2026-12-25T19:00:30.509921+00:00`. Every call returns a fresh timestamp.
- Empty body `{}` returned HTTP 201 in 5.62 seconds with 5 rows (4,020 bytes) and 19 fields, the defaults `mode` `search`, `searchQuery` `laptop` and `maxProducts` 5.
- `maxProducts`: the published schema lists 1 to 20 with default 5, while the Actor input schema accepts 1 to 1,000 with default 5. Through this gateway, `maxProducts` 20, 25 and 1000 all returned 20 rows (16,484 bytes), so 20 rows is the live cap.
- `maxProducts` 0 returned HTTP 400 in 0.61 seconds (123 bytes) with `{"error": {"type": "invalid-input", "message": "Input is not valid: Field input.maxProducts must be >= 1"}}`; `"abc"` returned HTTP 400 in 0.46 seconds (126 bytes) with `Input is not valid: Field input.maxProducts must be integer`.
- Invalid `mode` (`"bogus"`) returned HTTP 400 in 0.56 seconds (189 bytes) with `Input is not valid: Field input.mode must be equal to one of the allowed values: "search", "category", "direct_urls"`.
- Malformed JSON (`{not json`) returned HTTP 400 in 0.21 seconds (49 bytes) with plain text `The payload doesn't match the content-type header`.
- No match: `{"mode": "search", "searchQuery": "zzqqxxnonexistent987654321", "maxProducts": 5}` returned HTTP 201 in 7.22 seconds with `[]` (2 bytes, empty array), not an error and not a status row.
- Unknown direct URL: `{"mode": "direct_urls", "productUrls": ["https://example.com/not-bestbuy"], "maxProducts": 1}` returned HTTP 201 in 2.18 seconds with `[]` (2 bytes, empty array). A URL list that resolves to no Best Buy products is not an HTTP 400.
- Direct URL rows always include the 4 detail fields. The tested legacy `.p` link `https://www.bestbuy.com/site/apple-macbook-air-13-inch-laptop/6534606.p` resolved to SKU 6534606 (Apple MacBook Air 15-inch M2, $809.99) with 30 images, 46 specification pairs, 19 features and a 221-character description. Sending `productUrls` without `mode` returned the same detailed row in 2.43 seconds.
- Category mode: the tested `all-laptops` category URL returned 2 rows (1,627 bytes) in 5.44 seconds with 19 base fields; first row ASUS Zenbook 14 (SKU 6568759) at $639.99.
- Open box: `openBoxOnly: true` returns one row per SKU with the lowest-priced matching open-box offer. The 3 tested laptop rows had `condition` `Fair`, `openBoxCondition` 0 and URLs ending `/openbox?condition=fair`, with prices below `originalPrice`.
- Filter behavior tested on 2026-12-25: `brands` matched exact brand names; `minPrice` and `maxPrice` are inclusive USD bounds; `onSaleOnly` kept rows with positive savings; `minRating` kept rows at or above the threshold; `sortBy: "priceLow"` returned ascending prices. Best Buy search for `laptop` with `priceLow` returned accessories at $4.99 and $5.99, so a broad query can include related items.
- Monitor and proxy inputs: the RapidAPI gateway removes `body.onlyChanges`, `body.monitorId`, `body.firstRunMode`, `body.resetState` and `body.proxyConfiguration` before the request reaches the backend. Tested 2026-12-25: sending `{"mode": "search", "searchQuery": "laptop", "maxProducts": 2, "onlyChanges": true, "monitorId": "ie-probe-2026-12-25", "firstRunMode": "seedOnly"}` returned HTTP 201 in 3.53 seconds with 2 ordinary rows (1,577 bytes, 19 fields, no `change_type`), not a quiet baseline. This endpoint always returns current product rows; compare `price` between scheduled calls to track changes.
- Successful gateway calls tested on 2026-12-25 took 2.43 to 10.81 seconds; validation failures took 0.21 to 0.61 seconds. A request runs for at most 60 seconds.
- No Best Buy account, login, cookie, browser or Best Buy API key is needed on your side. Send your RapidAPI `x-rapidapi-key` and `x-rapidapi-host: best-buy-products-scraper.p.rapidapi.com` to `POST /` with a JSON body.

## Limits

- Up to 20 rows per request through this RapidAPI endpoint because the gateway adds `limit=20`. The published schema lists `maxProducts` 1 to 20 with default 5; the Actor input schema accepts 1 to 1,000 with default 5; an empty body returned 5 rows and `maxProducts` 25 and 1000 returned 20 rows on 2026-12-25.
- No offset, page or cursor input. To get more products, narrow or change the search query, filters, category URL or product URL list and send another request.
- A request runs for at most 60 seconds (gateway timeout) and returns what it has by then.
- Detail fields (`images`, `specifications`, `features`, `description`) appear only with `includeSpecifications: true` or in `direct_urls` mode, and can be empty lists, an empty object or an empty string when Best Buy does not supply them.
- `availability` and `isSponsored` are always `null` on this endpoint.
- A search that matches nothing or a URL list with no valid Best Buy product returns HTTP 201 with `[]`.
- A request body that is not valid JSON returns HTTP 400 with a plain-text message; invalid field values return HTTP 400 JSON with `error.type` `invalid-input` and a message naming the field.
- `onlyChanges`, `monitorId`, `firstRunMode`, `resetState` and `proxyConfiguration` are stripped by the gateway, so compare rows across calls yourself for price tracking.

## Plans and quotas

| Plan | Price | Monthly requests | Limit | Price per request |
|---|---:|---:|---|---:|
| BASIC | Free | 10 | hard cap | $0 |
| PRO | $25 | 5,647 | soft limit | $0.004427 |
| ULTRA | $75 | 16,942 | soft limit | $0.004427 |
| MEGA | $150 | 33,885 | soft limit | $0.004427 |

Read the live plans on the [Pricing tab](https://rapidapi.com/benthepythondev0/api/best-buy-products-scraper/pricing). Subscribe to a plan there, then send your `x-rapidapi-key` with `x-rapidapi-host: best-buy-products-scraper.p.rapidapi.com` and a JSON body such as `{"mode": "search", "searchQuery": "laptop", "maxProducts": 20}` to `POST /`. The same key, host and route work on every plan. Paid plans use soft limits and are billed per request over quota at about $0.004427 per request. There is no external checkout.

## FAQ

**What is the Best Buy Products Scraper?** It returns Best Buy product rows as a JSON array from one `POST /` request to `best-buy-products-scraper.p.rapidapi.com`. Each base row has 19 fields: `skuId`, `title`, `brand`, `modelNumber`, `price`, `originalPrice`, `savings`, `savingsPercent`, `onSale`, `rating`, `reviewCount`, `url`, `imageUrl`, `availability`, `isSponsored`, `condition`, `openBoxCondition`, `source` and `scrapedAt`.

**Do I need a Best Buy account, login, cookies or an API key?** No. You need only a RapidAPI subscription and your `x-rapidapi-key` for this listing. The endpoint returns public Best Buy product data and needs no Best Buy account, login, cookie, browser or Best Buy API key from you.

**Can I search by keyword, category URL or product URLs?** Yes. `mode: "search"` with `searchQuery` searches Best Buy; `mode: "category"` with `categoryUrl` reads a Best Buy category page; `mode: "direct_urls"` with `productUrls` reads specific product links. Tested: `{"mode": "search", "searchQuery": "laptop", "maxProducts": 20}` returned 20 rows in 6.19 seconds; the tested category URL returned 2 rows in 5.44 seconds; the tested legacy `.p` link returned its detailed SKU 6534606 row in 3.36 seconds, and `productUrls` without `mode` returned the same row.

**Can I filter by brand, price, rating, on sale or open box?** Yes. Tested examples: `brands: ["Lenovo"]` with `minPrice: 500`, `maxPrice: 1000` and `sortBy: "priceLow"` returned 3 Lenovo rows at $500.99 to $501.99 in 4.97 seconds; `minRating: 4.5` returned rows rated 4.9, 4.7 and 4.6 in 3.07 seconds; `onSaleOnly: true` returned 3 on-sale rows in 6.29 seconds; `openBoxOnly: true` returned 3 open-box rows (all `condition` `Fair`, `openBoxCondition` 0) in 5.34 seconds.

**How many products can I get in one request?** Up to 20 rows through this RapidAPI endpoint. `maxProducts` 20, 25 and 1000 all returned 20 rows on 2026-12-25; an empty body returned the default 5 rows. The published schema lists `maxProducts` 1 to 20 with default 5. Use a narrower query or another request for more rows.

**What are the units for price, savings, savingsPercent and rating?** `price`, `originalPrice` and `savings` are USD numbers (integer or decimal); `savingsPercent` is a percentage rounded to one decimal or `null` when there is no saving; `rating` is on a 0 to 5 scale; `reviewCount` is an integer aggregate count. `scrapedAt` is ISO 8601 UTC with microseconds.

**What are `images`, `specifications`, `features` and `description`?** They are the 4 detail fields added when `includeSpecifications: true` on search or category, and always included for `direct_urls` rows. Tested search row: 26 images, 40 specification pairs, 11 features, 330-character description. Tested direct URL row: 30 images, 46 specification pairs, 19 features, 221-character description. Best Buy numeric footnote entities can appear in feature and description text.

**Does the price change monitor work through this RapidAPI endpoint?** No. The gateway removes `onlyChanges`, `monitorId`, `firstRunMode` and `resetState` from the request body; tested on 2026-12-25, sending `onlyChanges: true` with `firstRunMode: "seedOnly"` returned 2 ordinary rows instead of a silent baseline. Each request returns current product rows, so schedule the same input and compare `price` and `scrapedAt` between runs if you want to track changes.

**What happens when the input is empty, has no match or is invalid?** An empty body `{}` returned HTTP 201 in 5.62 seconds with 5 rows (4,020 bytes). A search with no match returned HTTP 201 in 7.22 seconds with `[]` (2 bytes); an unknown direct URL also returned HTTP 201 with `[]` in 2.18 seconds. `maxProducts` 0 returned HTTP 400 with `Input is not valid: Field input.maxProducts must be >= 1`; `maxProducts` `"abc"` returned HTTP 400 with `Input is not valid: Field input.maxProducts must be integer`; invalid `mode` returned HTTP 400 naming the allowed values; malformed JSON returned HTTP 400 plain text `The payload doesn't match the content-type header`.

**Is there a free plan and how do I upgrade?** Free BASIC includes 10 requests a month with a hard cap. Paid plans are PRO $25 for 5,647 requests a month, ULTRA $75 for 16,942 and MEGA $150 for 33,885; paid plans use soft limits and are billed per request over quota at about $0.004427 per request. Subscribe or upgrade on the [Pricing tab](https://rapidapi.com/benthepythondev0/api/best-buy-products-scraper/pricing); the same `x-rapidapi-key`, host and `POST /` route work on every plan.

**Is this listing affiliated with Best Buy?** No. It is an independent listing and is not affiliated with or endorsed by Best Buy. It returns public Best Buy product data and keeps the canonical Best Buy product URL on every row (`url`). Keep that link when you show product data, check Best Buy's terms and the law of your country before republishing, and verify price and condition on the Best Buy product page before making a purchase or decision.

## Scope note

Tested facts on this page were checked through the RapidAPI gateway on 2026-12-25 with the provider's key and probe header `X-IE-Probe: 1` (21 gateway calls in the SEO/AEO audit), and the listed request bodies, row counts, byte sizes, field names and error messages match those measured responses. Earned-link gap for AEO only: no third-party editorial source or directory review cites `https://rapidapi.com/benthepythondev0/api/best-buy-products-scraper` as of 2026-12-25; this owned Markdown twin is the only AEO description of the listing. No outreach, purchases, account changes or submissions were made. This listing is independent and not affiliated with or endorsed by Best Buy or RapidAPI.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
