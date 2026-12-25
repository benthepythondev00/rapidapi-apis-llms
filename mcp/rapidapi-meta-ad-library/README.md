# Meta Ad Library Scraper MCP: Facebook & Instagram Ads

Public Facebook and Instagram ads from Meta Ad Library by keyword or Page ID: ad copy, headline, CTA, landing URL, platforms, run dates, media URLs and a stable ad ID.

Official MCP Registry: `io.github.benthepythondev00/rapidapi-meta-ad-library` version `1.0.0`.
RapidAPI listing: [Meta Ad Library Scraper: Facebook & Instagram Ads](https://rapidapi.com/benthepythondev0/api/meta-ad-library-scraper).

## Config snippet

```json
{"mcpServers":{"rapidapi-meta-ad-library":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"meta-ad-library-scraper.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Claude Code:

```bash
claude mcp add --transport http rapidapi-meta-ad-library https://mcp.rapidapi.com/ \
  --header "x-api-host: meta-ad-library-scraper.p.rapidapi.com" \
  --header "x-api-key: YOUR_RAPIDAPI_KEY"
```

## Tools

| Tool | What it returns | Rows per call |
| --- | --- | ---: |
| `Meta_Ad_Library_Scraper_Facebook__Instagram_Ads` | Search public Facebook and Instagram ads in Meta Ad Library by keyword or exact advertiser Page ID. Returns ad copy, headline, CTA, landing URL, platforms, run dates, media URLs and a stable ad ID as JSON, up to 20 ads per request. No Facebook login or cookies needed. | 20 |

## Example prompts


## Real sample result

First row from a live `tools/call` on 2026-12-24, trimmed:

```json
{}
```

## Pricing

- BASIC: Free for 10 requests/month (hard cap)
- PRO: $14.99/month for 1,500 requests/month (soft cap, billed per request above quota)
- ULTRA: $49.99/month for 5,000 requests/month (soft cap, billed per request above quota)
- MEGA: $149.99/month for 15,000 requests/month (soft cap, billed per request above quota)

Each tool call uses one request from the listing's RapidAPI quota. Check the linked RapidAPI listing for current prices, overage rates and terms.

## Links

- Registry: https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-meta-ad-library/versions/latest
- Docs and all entries: https://github.com/benthepythondev00/rapidapi-apis-llms/blob/main/agents.md
- OpenAPI and Markdown twin: https://raw.githubusercontent.com/benthepythondev00/rapidapi-apis-llms/main/apis/meta-ad-library-scraper.md

Independent product, not affiliated with or endorsed by RapidAPI, Zillow, Realtor.com, PadMapper, HotPads, Craigslist, Instagram or Meta.
