# Craigslist Real Estate MCP: FSBO Homes & Rental Posts

Craigslist FSBO homes and rental posts by city: price, beds, baths, sqft, neighborhood price-vs-median benchmarks, scam flag, contact fields and a 0-100 lead score.

Official MCP Registry: `io.github.benthepythondev00/rapidapi-craigslist-real-estate` version `1.0.0`.
RapidAPI listing: [Craigslist Real Estate Scraper](https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper).

## Config snippet

```json
{"mcpServers":{"rapidapi-craigslist-real-estate":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"craigslist-real-estate-scraper.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Claude Code:

```bash
claude mcp add --transport http rapidapi-craigslist-real-estate https://mcp.rapidapi.com/ \
  --header "x-api-host: craigslist-real-estate-scraper.p.rapidapi.com" \
  --header "x-api-key: YOUR_RAPIDAPI_KEY"
```

## Tools

| Tool | What it returns | Rows per call |
| --- | --- | ---: |
| `Craigslist_Real_Estate_Scraper` | Craigslist FSBO homes and rentals in any city as JSON, with neighborhood rent/price-vs-median benchmarks (neighborhood, medianGroup, medianGroupPrice, medianSampleSize, priceVsMedianPct, possibleScam), by-owner flag, 0-100 lead score, price, beds, baths, size, coordinates, photos, posting text, and poster phones/emails. Up to 10 results per request, as JSON. Structured fields and filters that Craigslist's 100-item RSS feed does not provide. | 10 |

## Example prompts

1. List Craigslist apartments for rent in sfbay under $2,000 with the price-vs-median percent.
2. Find FSBO homes for sale on Craigslist in Austin with owner contact details.
3. Flag Craigslist rental posts that are 50% or more below their neighborhood median.

## Real sample result

First row from a live `tools/call` on 2026-12-24, trimmed:

```json
{"post_id":"8021035797","title":"TMLP 16-mo. | Wood-Style Plank Flooring, Swimming Pool","price":4011,"bedrooms":1,"bathrooms":1,"sqft":675,"neighborhood":"200 infinity Way near Degree Lane and Infinity Way","priceVsMedianPct":null,"possibleScam":false,"by_owner":false,"lead_score":58,"url":"https://www.craigslist.org/view/d/mountain-view-tmlp-16-mo-wood-style/sit365ERBpDkgrB3qHEfjS"}
```

## Pricing

- BASIC: Free for 10 requests/month (hard cap)
- PRO: $24.99/month for 124 requests/month (soft cap, billed per request above quota)
- CUSTOM-RENTAL-BUNDLE: $32.49/month for 374 requests/month (soft cap, billed per request above quota)
- ULTRA: $49/month for 9,400 requests/month (soft cap, billed per request above quota)
- MEGA: $99/month for 19,100 requests/month (soft cap, billed per request above quota)

Each tool call uses one request from the listing's RapidAPI quota. Check the linked RapidAPI listing for current prices, overage rates and terms.

## Links

- Registry: https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-craigslist-real-estate/versions/latest
- Docs and all entries: https://github.com/benthepythondev00/rapidapi-apis-llms/blob/main/agents.md
- OpenAPI and Markdown twin: https://raw.githubusercontent.com/benthepythondev00/rapidapi-apis-llms/main/apis/craigslist-real-estate-scraper.md

Independent product, not affiliated with or endorsed by RapidAPI, Zillow, Realtor.com, PadMapper, HotPads, Craigslist, Instagram or Meta.
