# US Real Estate MCP: Realtor.com, Zillow & Rentals

US real estate search across Realtor.com and Zillow: homes for sale, sold and rentals plus Zillow property records by URL, ZPID or address.

Official MCP Registry: `io.github.benthepythondev00/rapidapi-us-real-estate` version `1.0.0`.
RapidAPI listing: [US Real Estate API: Realtor.com, Zillow, Rentals](https://rapidapi.com/benthepythondev0/api/us-real-estate-api-realtor-com-zillow-rentals).

## Config snippet

```json
{"mcpServers":{"rapidapi-us-real-estate":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"us-real-estate-api-realtor-com-zillow-rentals.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Claude Code:

```bash
claude mcp add --transport http rapidapi-us-real-estate https://mcp.rapidapi.com/ \
  --header "x-api-host: us-real-estate-api-realtor-com-zillow-rentals.p.rapidapi.com" \
  --header "x-api-key: YOUR_RAPIDAPI_KEY"
```

## Tools

| Tool | What it returns | Rows per call |
| --- | --- | ---: |
| `Realtorcom` | Realtor.com homes for sale, for rent, sold and pending by city, ZIP, county or address: price, beds, baths, sqft, address, coordinates, photos, listing agent and office with phone and email, estimate. Optional full records with price history, tax history and schools. As JSON, no login. | 20 |
| `Zillow_Property_Details` | Zillow property details API by URL, ZPID or US address: price, Zestimate, rent Zestimate, gross rental yield, stale flags, price and tax history, listing agent phone, schools, climate risk, comps, Walk Score and photos. Up to 4 homes per request. | 4 |
| `Zillow_Search` | Zillow homes for sale and recently sold homes by city, ZIP code or search link: price, address, beds, baths, living area, home type, days on Zillow, broker and coordinates. Optional full details with agent phone, price history and schools. As JSON, no login. | 20 |
| `Zillow_Rentals` | Zillow API alternative: export apartment and house rentals for any US city or ZIP with rent range, floor plans, available units, leasing phone, move-in specials and pet policy. Filters for rent, beds, baths and property type. Up to 20 results per request, as JSON. | 20 |
| `HotPads_Rentals` | Hotpads rental scraper API for US cities and ZIPs: up to 20 JSON rows per POST with rent range, beds, baths, sqft, address, coordinates, listed_at and a 0-100 lead score. Filters for price, beds, property type, pets and sortBy; includeDetails adds pet policy, schools and move-in dates. No login. | 20 |
| `PadMapper_Rentals` | PadMapper API alternative and rent change monitor for US and Canadian cities. Up to 20 results per request, as JSON. | 20 |
| `Apartmentscom_Rentals` | Apartments.com rentals API: US apartment rents, unit-level floor plans, open units, move-in specials, fees, pet policy and leasing phone as JSON. Up to 20 properties per request; hard-capped $0 BASIC tier (50 req/mo, no overages). | 20 |

## Example prompts

1. Find 3-bedroom homes for sale on Realtor.com in Austin, TX under $450,000.
2. Show Zillow rentals in 78704 with rent range, beds, baths and move-in specials.
3. Get Zillow property details and rent Zestimate for 7706 Cloudberry Cir, Austin, TX 78745.

## Real sample result

First row from a live `tools/call` on 2026-12-24, trimmed:

```json
{"propertyId":"7605755455","listingId":"3004123870","status":"for_sale","listPrice":150000,"beds":3,"baths":3,"sqft":2351,"yearBuilt":2002,"address":"13324 Thome Valley Dr, Del Valle, TX 78617","city":"Del Valle","state":"TX","zipCode":"78617","url":"https://www.realtor.com/realestateandhomes-detail/13324-Thome-Valley-Dr_Del-Valle_TX_78617_M76057-55455"}
```

## Pricing

- BASIC: Free for 10 requests/month (hard cap)
- PRO: $49/month for 13,900 requests/month (hard cap)
- ULTRA: $99/month for 28,200 requests/month (soft cap, billed per request above quota)
- MEGA: $249/month for 70,900 requests/month (soft cap, billed per request above quota)

Each tool call uses one request from the listing's RapidAPI quota. Check the linked RapidAPI listing for current prices, overage rates and terms.

## Links

- Registry: https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-us-real-estate/versions/latest
- Docs and all entries: https://github.com/benthepythondev00/rapidapi-apis-llms/blob/main/agents.md
- OpenAPI and Markdown twin: https://raw.githubusercontent.com/benthepythondev00/rapidapi-apis-llms/main/apis/us-real-estate-api-realtor-com-zillow-rentals.md

Independent product, not affiliated with or endorsed by RapidAPI, Zillow, Realtor.com, PadMapper, HotPads, Craigslist, Instagram or Meta.
