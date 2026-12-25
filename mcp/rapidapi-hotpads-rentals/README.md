# HotPads Rental Listings MCP: US Apartments & Houses

HotPads rental listings by US city or ZIP: rent range, beds, baths, sqft, address, coordinates, listed_at, pet policy, amenities and a 0-100 lead score.

Official MCP Registry: `io.github.benthepythondev00/rapidapi-hotpads-rentals` version `1.0.0`.
RapidAPI listing: [Hotpads Rental Scraper](https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper).

## Config snippet

```json
{"mcpServers":{"rapidapi-hotpads-rentals":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"hotpads-rental-scraper.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Claude Code:

```bash
claude mcp add --transport http rapidapi-hotpads-rentals https://mcp.rapidapi.com/ \
  --header "x-api-host: hotpads-rental-scraper.p.rapidapi.com" \
  --header "x-api-key: YOUR_RAPIDAPI_KEY"
```

## Tools

| Tool | What it returns | Rows per call |
| --- | --- | ---: |
| `Hotpads_Scraper` | Extract rental listings from Hotpads.com. Up to 20 results per request, as JSON. | 20 |

## Example prompts

1. Show 2-bedroom HotPads apartments for rent in Austin, TX under $2,000 a month.
2. Find pet-friendly HotPads rentals in 78758 with the move-in date and lead score.
3. Compare HotPads rents, sqft and amenities for buildings in San Francisco.

## Real sample result

First row from a live `tools/call` on 2026-12-24, trimmed:

```json
{"listing_id":"247c6u5","name":"The Landing","address":"1395 22nd St, San Francisco, CA 94107","price_min":4984,"price_max":15000,"beds_min":1,"beds_max":3,"baths_min":1,"sqft_min":529,"sqft_max":1501,"property_type":"large","lead_score":60,"url":"https://hotpads.com/the-landing-san-francisco-ca-94107-247c6u5/pad"}
```

## Pricing

- BASIC: Free for 10 requests/month (hard cap)
- PRO: $4.99/month for 1,500 requests/month (soft cap, billed per request above quota)
- ULTRA: $29.99/month for 12,000 requests/month (soft cap, billed per request above quota)
- CUSTOM-RENTAL-BUNDLE: $32.5/month for 12,000 requests/month (soft cap, billed per request above quota)
- MEGA: $99.99/month for 45,449 requests/month (soft cap, billed per request above quota)

Each tool call uses one request from the listing's RapidAPI quota. Check the linked RapidAPI listing for current prices, overage rates and terms.

## Links

- Registry: https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-hotpads-rentals/versions/latest
- Docs and all entries: https://github.com/benthepythondev00/rapidapi-apis-llms/blob/main/agents.md
- OpenAPI and Markdown twin: https://raw.githubusercontent.com/benthepythondev00/rapidapi-apis-llms/main/apis/hotpads-rental-scraper.md

Independent product, not affiliated with or endorsed by RapidAPI, Zillow, Realtor.com, PadMapper, HotPads, Craigslist, Instagram or Meta.
