---
name: benthepythondev0-rapidapi-mcp
title: RapidAPI MCP quickstart for AI agents
url: https://github.com/benthepythondev00/rapidapi-apis-llms/blob/main/agents.md
supported_surfaces: [mcp, rest]
description: >-
  Connect an AI agent to public web data APIs by benthepythondev0 on RapidAPI
  through the hosted MCP server at https://mcp.rapidapi.com/.
---

# AGENTS.md - RapidAPI MCP quickstart for AI agents

benthepythondev0 publishes 818 public RapidAPI APIs. RapidAPI exposes each public listing as an MCP tool through one hosted server, `https://mcp.rapidapi.com/` (Streamable HTTP), so an agent can pull property details, rental listings, home and rental search, Instagram comments or Meta ads with a RapidAPI key and no local server. This page covers the top endpoints with Official MCP Registry entries, checked live on 2026-12-24. Independent index, not affiliated with or endorsed by RapidAPI, Zillow, Realtor.com, PadMapper, HotPads, Craigslist, Instagram or Meta.

## Start here

- A task about property details, rental listings, home or rental search, Instagram comments or Meta ads: use one of the seven MCP servers below.
- Another API in the portfolio: open [llms.txt](llms.txt), pick a listing and use its `api_host` with the same `x-api-host` header.
- Plain HTTP instead of MCP: see "Call the REST gateway" below.

## Connect over MCP

Every connection sends two headers:

| Header | Value | Notes |
| --- | --- | --- |
| `x-api-host` | `<listing-slug>.p.rapidapi.com` | Selects the RapidAPI listing; the values are in the tools table. It is fixed in each registry entry. |
| `x-api-key` | `YOUR_RAPIDAPI_KEY` | A RapidAPI key subscribed to that listing. BASIC is free with 10 requests a month; paid plans add monthly requests. |

`tools/list` answers without a key and returns the exact tool name and JSON input schema. `tools/call` needs the key.

### Claude Code

```bash
claude mcp add --transport http rapidapi-zillow-property-details https://mcp.rapidapi.com/ \
  --header "x-api-host: zillow-detail-scraper1.p.rapidapi.com" \
  --header "x-api-key: YOUR_RAPIDAPI_KEY"
```

### Claude Desktop, Cursor, VS Code and other mcpServers clients

```json
{
  "mcpServers": {
    "rapidapi-zillow-property-details": {
      "type": "http",
      "url": "https://mcp.rapidapi.com/",
      "headers": {
        "x-api-host": "zillow-detail-scraper1.p.rapidapi.com",
        "x-api-key": "YOUR_RAPIDAPI_KEY"
      }
    }
  }
}
```

### Clients that only launch stdio servers

```bash
npx -y mcp-remote https://mcp.rapidapi.com/ \
  --header "x-api-host: zillow-detail-scraper1.p.rapidapi.com" \
  --header "x-api-key: $RAPIDAPI_KEY"
```

## Tools

| Official MCP Registry entry | Tool | `x-api-host` | Listing | What the tool returns | Rows per call |
| --- | --- | --- | --- | --- | ---: |
| `io.github.benthepythondev00/rapidapi-zillow-property-details` | `Zillow_Detail_Scraper` | `zillow-detail-scraper1.p.rapidapi.com` | [Zillow Detail Scraper](https://rapidapi.com/benthepythondev0/api/zillow-detail-scraper1) | Zillow property records by URL, ZPID or address: price, Zestimate, rent Zestimate, tax history, listing agent phone, schools, climate risk, comps, Walk Score and photos. | 20 |
| `io.github.benthepythondev00/rapidapi-padmapper-rentals` | `PadMapper_Rental_Scraper` | `padmapper-rental-scraper.p.rapidapi.com` | [PadMapper Rental Scraper](https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper) | PadMapper rental listings in US and Canadian cities: rent range, beds, baths, address, coordinates, amenities, pets, availability date, contact phone and a 0-100 lead score. | 20 |
| `io.github.benthepythondev00/rapidapi-hotpads-rentals` | `Hotpads_Scraper` | `hotpads-rental-scraper.p.rapidapi.com` | [Hotpads Rental Scraper](https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper) | HotPads rental listings by US city or ZIP: rent range, beds, baths, sqft, address, coordinates, listed_at, pet policy, amenities and a 0-100 lead score. | 20 |
| `io.github.benthepythondev00/rapidapi-craigslist-real-estate` | `Craigslist_Real_Estate_Scraper` | `craigslist-real-estate-scraper.p.rapidapi.com` | [Craigslist Real Estate Scraper](https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper) | Craigslist FSBO homes and rental posts by city: price, beds, baths, sqft, neighborhood price-vs-median benchmarks, scam flag, contact fields and a 0-100 lead score. | 10 |
| `io.github.benthepythondev00/rapidapi-us-real-estate` | `Realtorcom`, `Zillow_Property_Details`, `Zillow_Search`, `Zillow_Rentals`, `HotPads_Rentals`, `PadMapper_Rentals`, `Apartmentscom_Rentals` | `us-real-estate-api-realtor-com-zillow-rentals.p.rapidapi.com` | [US Real Estate API: Realtor.com, Zillow, Rentals](https://rapidapi.com/benthepythondev0/api/us-real-estate-api-realtor-com-zillow-rentals) | US real estate search across Realtor.com and Zillow: homes for sale, sold and rentals plus Zillow property records by URL, ZPID or address. | 20, 4, 20, 20, 20, 20, 20 |
| `io.github.benthepythondev00/rapidapi-instagram-comments` | `Instagram_Comments_Scraper` | `instagram-comments-scraper1.p.rapidapi.com` | [Instagram Comments Scraper](https://rapidapi.com/benthepythondev0/api/instagram-comments-scraper1) | Public Instagram post and reel comments: text, author, time, likes, verified badge and the post link. Up to 20 comments per request. | 20 |
| `io.github.benthepythondev00/rapidapi-meta-ad-library` | `Meta_Ad_Library_Scraper_Facebook__Instagram_Ads` | `meta-ad-library-scraper.p.rapidapi.com` | [Meta Ad Library Scraper: Facebook & Instagram Ads](https://rapidapi.com/benthepythondev0/api/meta-ad-library-scraper) | Public Facebook and Instagram ads from Meta Ad Library by keyword or Page ID: ad copy, headline, CTA, landing URL, platforms, run dates, media URLs and a stable ad ID. | 20 |

Full tool descriptions from `tools/list` on 2026-12-24:

- `Zillow_Detail_Scraper`: Zillow property details API by URL, ZPID or US address: price, Zestimate, rent Zestimate, gross rental yield, stale flags, price and tax history, listing agent phone, schools, climate risk, comps, Walk Score and photos. Up to 20 homes per request.
- `PadMapper_Rental_Scraper`: Returns PadMapper rental listings in any US or Canadian city: rent range, beds and baths, address, neighbourhood, coordinates, property type, amenities, pet policy, availability date, contact phone and a lead score. Up to 20 results per request, as JSON.
- `Hotpads_Scraper`: Extract rental listings from Hotpads.com. Up to 20 results per request, as JSON.
- `Craigslist_Real_Estate_Scraper`: Craigslist FSBO homes and rentals in any city as JSON, with neighborhood rent/price-vs-median benchmarks (neighborhood, medianGroup, medianGroupPrice, medianSampleSize, priceVsMedianPct, possibleScam), by-owner flag, 0-100 lead score, price, beds, baths, size, coordinates, photos, posting text, and poster phones/emails. Up to 10 results per request, as JSON. Structured fields and filters that Craigslist's 100-item RSS feed does not provide.
- `Realtorcom`: Realtor.com homes for sale, for rent, sold and pending by city, ZIP, county or address: price, beds, baths, sqft, address, coordinates, photos, listing agent and office with phone and email, estimate. Optional full records with price history, tax history and schools. As JSON, no login.
- `Zillow_Property_Details`: Zillow property details API by URL, ZPID or US address: price, Zestimate, rent Zestimate, gross rental yield, stale flags, price and tax history, listing agent phone, schools, climate risk, comps, Walk Score and photos. Up to 4 homes per request.
- `Zillow_Search`: Zillow homes for sale and recently sold homes by city, ZIP code or search link: price, address, beds, baths, living area, home type, days on Zillow, broker and coordinates. Optional full details with agent phone, price history and schools. As JSON, no login.
- `Zillow_Rentals`: Zillow API alternative: export apartment and house rentals for any US city or ZIP with rent range, floor plans, available units, leasing phone, move-in specials and pet policy. Filters for rent, beds, baths and property type. Up to 20 results per request, as JSON.
- `HotPads_Rentals`: Hotpads rental scraper API for US cities and ZIPs: up to 20 JSON rows per POST with rent range, beds, baths, sqft, address, coordinates, listed_at and a 0-100 lead score. Filters for price, beds, property type, pets and sortBy; includeDetails adds pet policy, schools and move-in dates. No login.
- `PadMapper_Rentals`: PadMapper API alternative and rent change monitor for US and Canadian cities. Up to 20 results per request, as JSON.
- `Apartmentscom_Rentals`: Apartments.com rentals API: US apartment rents, unit-level floor plans, open units, move-in specials, fees, pet policy and leasing phone as JSON. Up to 20 properties per request; hard-capped $0 BASIC tier (50 req/mo, no overages).
- `Instagram_Comments_Scraper`: Scrape Instagram comments from posts and reels without login: comment text, author, time, likes, verified badge and the post link. Up to 20 comments per request. PRO is $4.99 for 1,305 requests; a request that finds nothing returns one no_results row.
- `Meta_Ad_Library_Scraper_Facebook__Instagram_Ads`: Search public Facebook and Instagram ads in Meta Ad Library by keyword or exact advertiser Page ID. Returns ad copy, headline, CTA, landing URL, platforms, run dates, media URLs and a stable ad ID as JSON, up to 20 ads per request. No Facebook login or cookies needed.

## Call one tool directly

```bash
curl -sS https://mcp.rapidapi.com/ \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "x-api-host: zillow-detail-scraper1.p.rapidapi.com" \
  -H "x-api-key: $RAPIDAPI_KEY" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"Zillow_Detail_Scraper","arguments":{"homes":["https://www.zillow.com/homedetails/7706-Cloudberry-Cir-Austin-TX-78745/29503576_zpid/"],"maxComparables":0}}}'
```

Swap `x-api-host`, the tool name and the arguments for another row of the tools table. Each row links its RapidAPI listing, which documents every argument and response field.

## Live calls checked on 2026-12-22 and 2026-12-24

One `tools/call` per tool through `https://mcp.rapidapi.com/` returned rows:

| Tool | Arguments | Rows | Checked |
| --- | --- | ---: | --- |
| `Zillow_Detail_Scraper` | `{"homes":["https://www.zillow.com/homedetails/7706-Cloudberry-Cir-Austin-TX-78745/29503576_zpid/"],"maxComparables":0}` | 1 | 2026-12-24 |
| `PadMapper_Rental_Scraper` | `{"locations":["san-francisco-ca"],"maxListings":2}` | 2 | 2026-12-24 |
| `Hotpads_Scraper` | `{"location":"san-francisco-ca","maxListings":2}` | 2 | 2026-12-24 |
| `Craigslist_Real_Estate_Scraper` | `{"city":"sfbay","category":"apa","maxListings":2}` | 2 | 2026-12-24 |
| `Realtorcom` | `{"locations":["Austin, TX"],"maxResults":2}` | 2 | 2026-12-24 |
| `Instagram_Comments_Scraper` | `{"postUrls":["https://www.instagram.com/reel/DdG4RIxIPyf/"],"maxResults":2}` | 2 | 2026-12-22 |
| `Meta_Ad_Library_Scraper_Facebook__Instagram_Ads` | `{"keyword":"nike","country":"US","maxResults":2,"maxPages":1}` | 2 | 2026-12-22 |

## Pricing (snapshot 2026-12-24)

Prices and quotas come from the public RapidAPI hub data for each listing. Check the linked listing for live prices, overage rates and terms.

| Listing | Free BASIC | Cheapest paid |
| --- | --- | --- |
| [Zillow Detail Scraper](https://rapidapi.com/benthepythondev0/api/zillow-detail-scraper1) | 10 requests/month, hard cap | PRO $4.99/month for 359 requests |
| [PadMapper Rental Scraper](https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper) | 10 requests/month, hard cap | PRO $19/month for 5,000 requests |
| [Hotpads Rental Scraper](https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper) | 10 requests/month, hard cap | PRO $4.99/month for 1,500 requests |
| [Craigslist Real Estate Scraper](https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper) | 10 requests/month, hard cap | PRO $24.99/month for 124 requests |
| [US Real Estate API: Realtor.com, Zillow, Rentals](https://rapidapi.com/benthepythondev0/api/us-real-estate-api-realtor-com-zillow-rentals) | 10 requests/month, hard cap | PRO $49/month for 13,900 requests |
| [Instagram Comments Scraper](https://rapidapi.com/benthepythondev0/api/instagram-comments-scraper1) | 10 requests/month, hard cap | PRO $4.99/month for 1,305 requests |
| [Meta Ad Library Scraper: Facebook & Instagram Ads](https://rapidapi.com/benthepythondev0/api/meta-ad-library-scraper) | 10 requests/month, hard cap | PRO $14.99/month for 1,500 requests |

Every listed call uses one request from that listing's monthly quota. A request that finds nothing follows the listing's own empty-result rules.

## Official MCP Registry entries

| Registry name | Version URL | Listing |
| --- | --- | --- |
| `io.github.benthepythondev00/rapidapi-zillow-property-details` | [versions/latest](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-zillow-property-details/versions/latest) | https://rapidapi.com/benthepythondev0/api/zillow-detail-scraper1 |
| `io.github.benthepythondev00/rapidapi-padmapper-rentals` | [versions/latest](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-padmapper-rentals/versions/latest) | https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper |
| `io.github.benthepythondev00/rapidapi-hotpads-rentals` | [versions/latest](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-hotpads-rentals/versions/latest) | https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper |
| `io.github.benthepythondev00/rapidapi-craigslist-real-estate` | [versions/latest](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-craigslist-real-estate/versions/latest) | https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper |
| `io.github.benthepythondev00/rapidapi-us-real-estate` | [versions/latest](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-us-real-estate/versions/latest) | https://rapidapi.com/benthepythondev0/api/us-real-estate-api-realtor-com-zillow-rentals |
| `io.github.benthepythondev00/rapidapi-instagram-comments` | [versions/latest](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-instagram-comments/versions/latest) | https://rapidapi.com/benthepythondev0/api/instagram-comments-scraper1 |
| `io.github.benthepythondev00/rapidapi-meta-ad-library` | [versions/latest](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-meta-ad-library/versions/latest) | https://rapidapi.com/benthepythondev0/api/meta-ad-library-scraper |

Each entry points at `https://mcp.rapidapi.com/` with the fixed `x-api-host` header and the secret `x-api-key` header, so MCP clients that read the Registry can connect with a RapidAPI key alone.

## Real estate listings: config, example prompts and sample result

Each real estate listing source below has its own Official MCP Registry entry, a copy-paste client config, three example prompts and a real sample result from a live call on 2026-12-24.

### Zillow Property Details MCP: Price, Zestimate & Comps (io.github.benthepythondev00/rapidapi-zillow-property-details)

Tool: `Zillow_Detail_Scraper`. x-api-host: `zillow-detail-scraper1.p.rapidapi.com`. Listing: [Zillow Detail Scraper](https://rapidapi.com/benthepythondev0/api/zillow-detail-scraper1).

Config snippet:

```json
{"mcpServers":{"rapidapi-zillow-property-details":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"zillow-detail-scraper1.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Example prompts:

1. Get Zillow price, Zestimate and rent Zestimate for 7706 Cloudberry Cir, Austin, TX 78745.
2. Compare the Zillow property details and price history of two Zillow URLs.
3. Find the gross rental yield and stale-listing flags for these ZPID links.

Real sample result (2026-12-24, first row, trimmed):

```json
{"zpid":"29503576","homeStatus":"FOR_SALE","address":"7706 Cloudberry Cir, Austin, TX 78745","price":375000,"zestimate":369700,"rentZestimate":2188,"bedrooms":3,"bathrooms":2,"livingArea":1090,"yearBuilt":1980,"daysOnZillow":13,"url":"https://www.zillow.com/homedetails/7706-Cloudberry-Cir-Austin-TX-78745/29503576_zpid/"}
```

### PadMapper Rental Listings MCP: US & Canada Rentals (io.github.benthepythondev00/rapidapi-padmapper-rentals)

Tool: `PadMapper_Rental_Scraper`. x-api-host: `padmapper-rental-scraper.p.rapidapi.com`. Listing: [PadMapper Rental Scraper](https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper).

Config snippet:

```json
{"mcpServers":{"rapidapi-padmapper-rentals":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"padmapper-rental-scraper.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Example prompts:

1. List 2-bedroom PadMapper rentals in Austin, TX under $2,500 a month.
2. Compare rents for pet-friendly apartments in San Francisco from PadMapper.
3. Get the phone number and 0-100 lead score for PadMapper rentals in Seattle.

Real sample result (2026-12-24, first row, trimmed):

```json
{"listing_id":58575010,"name":"Blueground San Francisco","address":"149 San Francisco New Montgomery St #1163, San Francisco, CA 94105","price_min":2890,"price_max":11200,"beds_min":0,"beds_max":2,"baths_min":1,"property_type":"Apartment","pets_allowed":["Cats","Dogs"],"phone":"(415) 964-3025","lead_score":46,"url":"https://www.padmapper.com/buildings/1717500/blueground-san-francisco-apartments-at-149-san-francisco-new-montgomery-st-san-francisco-ca-94105"}
```

### HotPads Rental Listings MCP: US Apartments & Houses (io.github.benthepythondev00/rapidapi-hotpads-rentals)

Tool: `Hotpads_Scraper`. x-api-host: `hotpads-rental-scraper.p.rapidapi.com`. Listing: [Hotpads Rental Scraper](https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper).

Config snippet:

```json
{"mcpServers":{"rapidapi-hotpads-rentals":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"hotpads-rental-scraper.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Example prompts:

1. Show 2-bedroom HotPads apartments for rent in Austin, TX under $2,000 a month.
2. Find pet-friendly HotPads rentals in 78758 with the move-in date and lead score.
3. Compare HotPads rents, sqft and amenities for buildings in San Francisco.

Real sample result (2026-12-24, first row, trimmed):

```json
{"listing_id":"247c6u5","name":"The Landing","address":"1395 22nd St, San Francisco, CA 94107","price_min":4984,"price_max":15000,"beds_min":1,"beds_max":3,"baths_min":1,"sqft_min":529,"sqft_max":1501,"property_type":"large","lead_score":60,"url":"https://hotpads.com/the-landing-san-francisco-ca-94107-247c6u5/pad"}
```

### Craigslist Real Estate MCP: FSBO Homes & Rental Posts (io.github.benthepythondev00/rapidapi-craigslist-real-estate)

Tool: `Craigslist_Real_Estate_Scraper`. x-api-host: `craigslist-real-estate-scraper.p.rapidapi.com`. Listing: [Craigslist Real Estate Scraper](https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper).

Config snippet:

```json
{"mcpServers":{"rapidapi-craigslist-real-estate":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"craigslist-real-estate-scraper.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Example prompts:

1. List Craigslist apartments for rent in sfbay under $2,000 with the price-vs-median percent.
2. Find FSBO homes for sale on Craigslist in Austin with owner contact details.
3. Flag Craigslist rental posts that are 50% or more below their neighborhood median.

Real sample result (2026-12-24, first row, trimmed):

```json
{"post_id":"8021035797","title":"TMLP 16-mo. | Wood-Style Plank Flooring, Swimming Pool","price":4011,"bedrooms":1,"bathrooms":1,"sqft":675,"neighborhood":"200 infinity Way near Degree Lane and Infinity Way","priceVsMedianPct":null,"possibleScam":false,"by_owner":false,"lead_score":58,"url":"https://www.craigslist.org/view/d/mountain-view-tmlp-16-mo-wood-style/sit365ERBpDkgrB3qHEfjS"}
```

### US Real Estate MCP: Realtor.com, Zillow & Rentals (io.github.benthepythondev00/rapidapi-us-real-estate)

Tools: `Realtorcom`, `Zillow_Property_Details`, `Zillow_Search`, `Zillow_Rentals`, `HotPads_Rentals`, `PadMapper_Rentals`, `Apartmentscom_Rentals`. x-api-host: `us-real-estate-api-realtor-com-zillow-rentals.p.rapidapi.com`. Listing: [US Real Estate API: Realtor.com, Zillow, Rentals](https://rapidapi.com/benthepythondev0/api/us-real-estate-api-realtor-com-zillow-rentals).

Config snippet:

```json
{"mcpServers":{"rapidapi-us-real-estate":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"us-real-estate-api-realtor-com-zillow-rentals.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Example prompts:

1. Find 3-bedroom homes for sale on Realtor.com in Austin, TX under $450,000.
2. Show Zillow rentals in 78704 with rent range, beds, baths and move-in specials.
3. Get Zillow property details and rent Zestimate for 7706 Cloudberry Cir, Austin, TX 78745.

Real sample result (2026-12-24, first row, trimmed):

```json
{"propertyId":"7605755455","listingId":"3004123870","status":"for_sale","listPrice":150000,"beds":3,"baths":3,"sqft":2351,"yearBuilt":2002,"address":"13324 Thome Valley Dr, Del Valle, TX 78617","city":"Del Valle","state":"TX","zipCode":"78617","url":"https://www.realtor.com/realestateandhomes-detail/13324-Thome-Valley-Dr_Del-Valle_TX_78617_M76057-55455"}
```

## Call the REST gateway

The same RapidAPI key also works on each listing's REST host:

```bash
curl -X POST "https://padmapper-rental-scraper.p.rapidapi.com/" \
  -H "X-RapidAPI-Key: $RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: padmapper-rental-scraper.p.rapidapi.com" \
  -H "Content-Type: application/json" \
  -d '{"locations":["san-francisco-ca"],"maxListings":2}'
```

## More in this index

- [llms.txt](llms.txt): root index of all 818 public APIs, pricing rules and call instructions.
- [apis.json](apis.json): structured catalog with plans, endpoints, hosts and canonical links.
- [pricing.md](pricing.md): plan prices and per-request rates for the top 100 APIs.
- [profile.md](profile.md): Markdown twin of the provider profile.
- [README.md](README.md): repository guide and offline tests.
- [rapidapi-real-estate-mcp](https://github.com/benthepythondev00/rapidapi-real-estate-mcp): optional local stdio server for four real estate listings with `x-rapidapi-key` auth.

## Scope

Independent index generated from public RapidAPI hub data and live `tools/list` responses. Prices, quotas and live call rows are a 2026-12-24 snapshot. Not affiliated with or endorsed by RapidAPI, Zillow, Realtor.com, PadMapper, HotPads, Craigslist, Instagram or Meta.
