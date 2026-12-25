# Zillow Property Details MCP: Price, Zestimate & Comps

Zillow property records by URL, ZPID or address: price, Zestimate, rent Zestimate, tax history, listing agent phone, schools, climate risk, comps, Walk Score and photos.

Official MCP Registry: `io.github.benthepythondev00/rapidapi-zillow-property-details` version `1.0.1`.
RapidAPI listing: [Zillow Detail Scraper](https://rapidapi.com/benthepythondev0/api/zillow-detail-scraper1).

## Config snippet

```json
{"mcpServers":{"rapidapi-zillow-property-details":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"zillow-detail-scraper1.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Claude Code:

```bash
claude mcp add --transport http rapidapi-zillow-property-details https://mcp.rapidapi.com/ \
  --header "x-api-host: zillow-detail-scraper1.p.rapidapi.com" \
  --header "x-api-key: YOUR_RAPIDAPI_KEY"
```

## Tools

| Tool | What it returns | Rows per call |
| --- | --- | ---: |
| `Zillow_Detail_Scraper` | Zillow property details API by URL, ZPID or US address: price, Zestimate, rent Zestimate, gross rental yield, stale flags, price and tax history, listing agent phone, schools, climate risk, comps, Walk Score and photos. Up to 20 homes per request. | 20 |

## Example prompts

1. Get Zillow price, Zestimate and rent Zestimate for 7706 Cloudberry Cir, Austin, TX 78745.
2. Compare the Zillow property details and price history of two Zillow URLs.
3. Find the gross rental yield and stale-listing flags for these ZPID links.

## Real sample result

First row from a live `tools/call` on 2026-12-24, trimmed:

```json
{"zpid":"29503576","homeStatus":"FOR_SALE","address":"7706 Cloudberry Cir, Austin, TX 78745","price":375000,"zestimate":369700,"rentZestimate":2188,"bedrooms":3,"bathrooms":2,"livingArea":1090,"yearBuilt":1980,"daysOnZillow":13,"url":"https://www.zillow.com/homedetails/7706-Cloudberry-Cir-Austin-TX-78745/29503576_zpid/"}
```

## Pricing

- BASIC: Free for 10 requests/month (hard cap)
- PRO: $4.99/month for 359 requests/month (soft cap, billed per request above quota)
- ULTRA: $29.99/month for 2,162 requests/month (soft cap, billed per request above quota)
- CUSTOM-RENTAL-BUNDLE: $32.5/month for 2,883 requests/month (soft cap, billed per request above quota)
- MEGA: $99.99/month for 7,210 requests/month (soft cap, billed per request above quota)

Each tool call uses one request from the listing's RapidAPI quota. Check the linked RapidAPI listing for current prices, overage rates and terms.

## Links

- Registry: https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-zillow-property-details/versions/latest
- Docs and all entries: https://github.com/benthepythondev00/rapidapi-apis-llms/blob/main/agents.md
- OpenAPI and Markdown twin: https://raw.githubusercontent.com/benthepythondev00/rapidapi-apis-llms/main/apis/zillow-detail-scraper1.md

Independent product, not affiliated with or endorsed by RapidAPI, Zillow, Realtor.com, PadMapper, HotPads, Craigslist, Instagram or Meta.
