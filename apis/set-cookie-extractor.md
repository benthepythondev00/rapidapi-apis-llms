# Set-Cookie Extractor

> Extract Set-Cookie response headers from URLs and export cookie names, values, domain/path, expiry, SameSite, Secure and HttpOnly flags. Up to 20 results per request, as JSON.

- **Canonical listing:** https://rapidapi.com/benthepythondev0/api/set-cookie-extractor
- **Provider:** https://rapidapi.com/user/benthepythondev0
- **Category:** Business
- **API host:** set-cookie-extractor.p.rapidapi.com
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
| MEGA | $99.99 | 50,000 | $0.002 | soft limit, billed per request |

## Endpoints

| Method | Route | Name |
| --- | --- | --- |
| POST | / | Set-Cookie Extractor |

## Quick start

Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:

```bash
curl -X POST "https://set-cookie-extractor.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: set-cookie-extractor.p.rapidapi.com"
```

Add the request body or query parameters documented on the canonical listing. The listing page is the source of truth for parameters, response fields and live examples.

## Tested request and response (2026-12-22)

Send one `POST /` request to `set-cookie-extractor.p.rapidapi.com` with your RapidAPI key. The JSON body accepts `targets` (array of URL strings) and `maxResults` (integer 1 to 20, default 20). An empty body `{}` or a body without `targets` reads the default target `https://httpbingo.org/cookies/set?apify=actor`. No login, account, cookie, browser or proxy is needed on your side.

```bash
curl --request POST --url https://set-cookie-extractor.p.rapidapi.com/ \
  --header 'Content-Type: application/json' \
  --header 'x-rapidapi-host: set-cookie-extractor.p.rapidapi.com' \
  --header 'x-rapidapi-key: YOUR_KEY' \
  --data '{"targets": ["https://httpbingo.org/cookies/set?apify=actor"], "maxResults": 10}'
```

Tested through the RapidAPI gateway on 2026-12-22 with that body: HTTP 201 in 11.04 seconds, 1 row (422 bytes) and 14 fields. An empty body `{}` answered HTTP 201 in 3.84 seconds with the same default row, and `{"maxResults": 10}` answered HTTP 201 in 2.49 seconds with 1 row (422 bytes). Working calls after the first took 2.0 to 4.8 seconds; validation failures took 0.12 to 0.5 seconds. A request runs for at most 60 seconds and returns what it has by then.

### Tested response row (2026-12-22)

The row from the default example call:

```json
{
  "input_url": "https://httpbingo.org/cookies/set?apify=actor",
  "source_url": "https://httpbingo.org/cookies/set?apify=actor",
  "status_code": 302,
  "cookie_name": "apify",
  "cookie_value": "actor",
  "domain": null,
  "path": "/",
  "expires": null,
  "max_age": null,
  "same_site": null,
  "secure": true,
  "http_only": true,
  "raw_set_cookie": "apify=actor; Path=/; HttpOnly; Secure",
  "source": "cookie"
}
```

## Request fields

| Field | Type | Default | Bounds and behavior |
| --- | --- | --- | --- |
| `targets` | array of URL strings | `["https://httpbingo.org/cookies/set?apify=actor"]` | URLs to request and read `Set-Cookie` response headers from. A string instead of an array, or an empty array, returns HTTP 400. |
| `maxResults` | integer | 20 | Published schema range 1 to 20. The effective limit is 20 rows per request in total across all targets; `maxResults` 50 with one cookie returned 1 row, and with 25 cookies returned 20 rows. |

## Response fields

The response is a JSON array with one object per cookie, at most 20 rows per request in total. A normal row has these 14 fields in this order:

| Field | Type | Example or unit (2026-12-22) |
| --- | --- | --- |
| `input_url` | string | Requested URL: `https://httpbingo.org/cookies/set?apify=actor` |
| `source_url` | string | URL whose response carried the header. Equals `input_url` because redirects are not followed. |
| `status_code` | integer HTTP status | `302` in the default row, `200` for the httpbingo response-headers rows |
| `cookie_name` | string or null | `apify` |
| `cookie_value` | string or null | `actor` |
| `domain` | string or null | `example.com` when the header sets `Domain`; null when omitted |
| `path` | string or null | `/` |
| `expires` | HTTP date string or null | `Wed, 21 Oct 2026 07:28:00 GMT`, not ISO 8601 |
| `max_age` | string of seconds or null | `"3600"` for `Max-Age=3600`; a string, not an integer |
| `same_site` | string or null | Value as sent, for example `Lax` |
| `secure` | boolean | `true` when the header carries `Secure`, else `false` |
| `http_only` | boolean | `true` when the header carries `HttpOnly`, else `false` |
| `raw_set_cookie` | string | Full header value: `apify=actor; Path=/; HttpOnly; Secure` |
| `source` | string | Constant `cookie` |

`domain`, `path`, `expires`, `max_age` and `same_site` are `null` when the header omits them. A response with more than one `Set-Cookie` header returns one row per cookie: `apify=actor&session=abc123` returned 2 rows (910 bytes) with `session` value `abc123`.

## Unparseable Set-Cookie header row

A `Set-Cookie` header that cannot be parsed returns a short row with only 4 fields: `input_url`, `source_url`, `raw_set_cookie` and `source`. Tested with httpbingo response-headers `Set-Cookie: bad`: HTTP 201 in 2.87 seconds, 1 row (198 bytes), `raw_set_cookie` `bad` and `source` `cookie`. `status_code`, `cookie_name`, `cookie_value`, `domain`, `path`, `expires`, `max_age`, `same_site`, `secure` and `http_only` are absent from that row.

## Units and edge cases

- Redirects are not followed. `input_url` and `source_url` equal the requested URL and `status_code` is that response's status, 302 in the default httpbingo example.
- The 20-row cap is per request across all targets, not per target. A 25-cookie target with `maxResults` 50 returned 20 rows (15,048 bytes, 2.99 seconds) and with `maxResults` 10 returned 10 rows (7,528 bytes, 2.71 seconds). Two 25-cookie targets with `maxResults` 50 returned 20 rows from the first target only (15,048 bytes, 4.79 seconds). A 1-cookie target followed by a 25-cookie target with `maxResults` 50 returned 20 rows covering both targets (14,724 bytes, 4.84 seconds).
- Row order follows the response header order, not the query order. The 25-cookie `c1` to `c25` query returned `c20` first.
- A URL with no `Set-Cookie` header (`https://example.com/`), a malformed URL (`not a url`) and an unresolvable host each return HTTP 201 with `[]` (2 bytes), not HTTP 400. Failed targets are logged and skipped, and the remaining targets still run.
- Attribute parsing was tested with `Set-Cookie: a=1; Path=/; Max-Age=3600; SameSite=Lax; Secure; HttpOnly`: HTTP 201 in 3.97 seconds, 1 row (621 bytes), `status_code` 200, `max_age` `"3600"`, `same_site` `"Lax"`, `secure` true and `http_only` true. With `Set-Cookie: b=2; Expires=Wed, 21 Oct 2026 07:28:00 GMT; Domain=example.com; Path=/`: HTTP 201 in 2.36 seconds, 1 row (711 bytes), `domain` `example.com`, `path` `/`, `expires` `Wed, 21 Oct 2026 07:28:00 GMT`, `secure` false, `http_only` false and `status_code` 200.
- Invalid inputs return HTTP 400 with JSON `error.type` `invalid-input` and a message naming the field: `targets` as a string or `[]` returns `Input is not valid: Field input.targets must be array`; `maxResults` 0 returns `Input is not valid: Field input.maxResults must be >= 1`; `maxResults` `"10"` returns `Input is not valid: Field input.maxResults must be integer`. A malformed JSON body `{not json` returns HTTP 400 in 0.12 seconds with the plain-text body `The payload doesn't match the content-type header` (49 bytes).
- Free BASIC includes 10 requests a month with a hard cap. Paid plans are PRO $4.99/month for 1,500 requests (the lowest-cost paid plan by monthly price), ULTRA $29.99/month for 12,000 and MEGA $99.99/month for 50,000, all soft limits billed per request over quota. Compare and upgrade on the [Pricing tab](https://rapidapi.com/benthepythondev0/api/set-cookie-extractor/pricing); the same key, host and `POST /` route work on every plan. There is no external checkout.

## FAQ

**What is the Set-Cookie Extractor API?** It sends an HTTP request to each target URL and returns the `Set-Cookie` response headers as a JSON array of cookie rows, with no login, cookie jar, browser or proxy on your side.

**How do I call it?** Subscribe to a free or paid plan on the [listing page](https://rapidapi.com/benthepythondev0/api/set-cookie-extractor), copy your `x-rapidapi-key`, and send `POST /` to `set-cookie-extractor.p.rapidapi.com` with `Content-Type: application/json` and a body such as `{"targets": ["https://httpbingo.org/cookies/set?apify=actor"], "maxResults": 10}`.

**How many rows can I get in one request?** At most 20 rows in total per request across all targets. `maxResults` accepts 1 to 20 with a default of 20.

**What does a normal row contain and what are the units?** Up to 14 fields: `input_url`, `source_url`, `status_code`, `cookie_name`, `cookie_value`, `domain`, `path`, `expires`, `max_age`, `same_site`, `secure`, `http_only`, `raw_set_cookie` and `source`. `max_age` is a string of seconds (`"3600"`), `expires` is an HTTP date string (`Wed, 21 Oct 2026 07:28:00 GMT`), `same_site` is the value as sent, and `secure` and `http_only` are booleans.

**What happens with an unparseable Set-Cookie header?** The row has only 4 fields: `input_url`, `source_url`, `raw_set_cookie` and `source`.

**What happens when a URL sets no cookie or cannot be fetched?** The call still answers HTTP 201 with `[]` (2 bytes). Failed targets are logged and skipped, and other targets in the same request still run.

**Is there a free plan and how do I upgrade?** BASIC is free with 10 requests a month and a hard cap. Paid plans start at PRO $4.99/month for 1,500 requests on the [Pricing tab](https://rapidapi.com/benthepythondev0/api/set-cookie-extractor/pricing).

## Scope note

Tested facts on this page were checked through the RapidAPI gateway on 2026-12-22 with the provider's key and probe header `X-IE-Probe: 1`, using 26 calls. This listing is independent and not affiliated with, endorsed by, or sponsored by RapidAPI or httpbingo.org.

## Scope

Markdown twin generated from public RapidAPI hub data on 2026-12-23. Independent index; not affiliated with or endorsed by RapidAPI.
