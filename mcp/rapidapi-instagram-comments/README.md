# Instagram Comments Scraper MCP: Post & Reel Comments

Public Instagram post and reel comments: text, author, time, likes, verified badge and the post link. Up to 20 comments per request.

Official MCP Registry: `io.github.benthepythondev00/rapidapi-instagram-comments` version `1.0.0`.
RapidAPI listing: [Instagram Comments Scraper](https://rapidapi.com/benthepythondev0/api/instagram-comments-scraper1).

## Config snippet

```json
{"mcpServers":{"rapidapi-instagram-comments":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"instagram-comments-scraper1.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Claude Code:

```bash
claude mcp add --transport http rapidapi-instagram-comments https://mcp.rapidapi.com/ \
  --header "x-api-host: instagram-comments-scraper1.p.rapidapi.com" \
  --header "x-api-key: YOUR_RAPIDAPI_KEY"
```

## Tools

| Tool | What it returns | Rows per call |
| --- | --- | ---: |
| `Instagram_Comments_Scraper` | Scrape Instagram comments from posts and reels without login: comment text, author, time, likes, verified badge and the post link. Up to 20 comments per request. PRO is $4.99 for 1,305 requests; a request that finds nothing returns one no_results row. | 20 |

## Example prompts


## Real sample result

First row from a live `tools/call` on 2026-12-24, trimmed:

```json
{}
```

## Pricing

- BASIC: Free for 10 requests/month (hard cap)
- PRO: $4.99/month for 1,305 requests/month (soft cap, billed per request above quota)
- ULTRA: $29.99/month for 12,000 requests/month (soft cap, billed per request above quota)
- MEGA: $99.99/month for 50,000 requests/month (soft cap, billed per request above quota)

Each tool call uses one request from the listing's RapidAPI quota. Check the linked RapidAPI listing for current prices, overage rates and terms.

## Links

- Registry: https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Frapidapi-instagram-comments/versions/latest
- Docs and all entries: https://github.com/benthepythondev00/rapidapi-apis-llms/blob/main/agents.md
- OpenAPI and Markdown twin: https://raw.githubusercontent.com/benthepythondev00/rapidapi-apis-llms/main/apis/instagram-comments-scraper1.md

Independent product, not affiliated with or endorsed by RapidAPI, Zillow, Realtor.com, PadMapper, HotPads, Craigslist, Instagram or Meta.
