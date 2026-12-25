# PadMapper Rental Listings MCP: US & Canada Rentals

PadMapper rental listings in US and Canadian cities: rent range, beds, baths, address, coordinates, amenities, pets, availability date, contact phone and a 0-100 lead score.

Official MCP Registry: `io.github.benthepythondev00/rapidapi-padmapper-rentals` version `1.0.1`.
RapidAPI listing: [PadMapper Rental Scraper](https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper).

## Config snippet

```json
{"mcpServers":{"rapidapi-padmapper-rentals":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"padmapper-rental-scraper.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Claude Code:

```bash
claude mcp add --transport http rapidapi-padmapper-rentals https://mcp.rapidapi.com/ \
  --header "x-api-host: padmapper-rental-scraper.p.rapidapi.com" \
  --header "x-api-key: YOUR_RAPIDAPI_KEY"
```

## Tools

| Tool | What it returns | Rows per call |
| --- | --- | ---: |
| `PadMapper_Rental_Scraper` | Returns PadMapper rental listings in any US or Canadian city: rent range, beds and baths, address, neighbourhood, coordinates, property type, amenities, pet policy, availability date, contact phone and a lead score. Up to 20 results per request, as JSON. | 20 |

## Example prompts

1. List 2-bedroom PadMapper rentals in Austin, TX under $2,500 a month.
2. Compare rents for pet-friendly apartments in San Francisco from PadMapper.
3. Get the phone number and 0-100 lead score for PadMapper rentals in Seattle.

## Real sample result

First row from a live `tools/call` on 2026-12-24, trimmed:

```json
{"listing_id":58575010,"name":"Blueground San Francisco","address":"149 San Francisco New Montgomery St #1163, San Francisco, CA 94105","price_min":2890,"price_max":11200,"beds_min":0,"beds_max":2,"baths_min":1,"property_type":"Apartment","pets_allowed":["Cats","Dogs"],"phone":"(415) 964-3025","lead_score":46,"url":"https://www.padmapper.com/buildings/1717500/blueground-san-francisco-apartments-at-149-san-francisco-new-montgomery-st-san-francisco-ca-94105"}
```

## Pricing

- BASIC: Free for 10 requests/month (hard cap)
- PRO: $19/month for 5,000 requests/month (hard cap)
- ULTRA: $29.99/month for 11,394 requests/month (soft cap, billed per request above quota)
- CUSTOM-RENTAL-BUNDLE: $32.5/month for 11,394 requests/month (soft cap, billed per request above quota)
- MEGA: $99/month for 28,000 requests/month (soft cap, billed per request above quota)

Each tool call uses one request from the listing's RapidAPI quota. Check the linked RapidAPI listing for current prices, overage rates and terms.

## Links

- Registry: https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-padmapper-rentals/versions/latest
- Docs and all entries: https://github.com/benthepythondev00/rapidapi-apis-llms/blob/main/agents.md
- OpenAPI and Markdown twin: https://raw.githubusercontent.com/benthepythondev00/rapidapi-apis-llms/main/apis/padmapper-rental-scraper.md

Independent product, not affiliated with or endorsed by RapidAPI, Zillow, Realtor.com, PadMapper, HotPads, Craigslist, Instagram or Meta.
