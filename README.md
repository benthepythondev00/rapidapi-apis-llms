# benthepythondev0 RapidAPI APIs: llms.txt and Markdown twins

A machine-readable index of the public RapidAPI APIs published by Ben ([benthepythondev0 on RapidAPI](https://rapidapi.com/user/benthepythondev0)), generated from RapidAPI's public hub GraphQL data.

RapidAPI does not publish an agent index or Markdown twins for its pages: `https://rapidapi.com/llms.txt` returns HTTP 404, and `https://rapidapi.com/user/benthepythondev0.md` serves the same HTML app shell as the provider page (checked 2026-12-15). `Accept: text/markdown` also returns HTML. This repository supplies an `llms.txt` index, a Markdown twin of the provider profile, and a Markdown twin for every public API listing.

## What is inside

| File | What it contains |
| --- | --- |
| [llms.txt](llms.txt) | Root index for AI agents: key facts, index files, the 20 most subscribed APIs with live prices, category counts and call instructions. |
| [profile.md](profile.md) | Markdown twin of the RapidAPI provider profile: totals, most subscribed APIs, categories, pricing notes and live product links. |
| [pricing.md](pricing.md) | Plan price table for the 100 most subscribed APIs, with BASIC free quotas, cheapest paid plan, monthly requests and cost per 1,000 requests. |
| [llms-full.txt](llms-full.txt) | All public APIs, one line each: Markdown twin, description, pricing, subscriptions and canonical page. |
| [apis.json](apis.json) | Structured catalog with every API's id, slug, description, category, subscriptions, rating, endpoints, plans, canonical URL and twin path. |
| [apis/](apis/) | One Markdown twin per public API listing with key facts, plan table, endpoint table, cURL example and canonical link. |
| [agents.md](agents.md) | Agent MCP quickstart: connect to RapidAPI's hosted MCP server, the seven real estate and top tools, and their Official MCP Registry entries. |
| [context7.json](context7.json) | Context7 LLM docs index configuration and agent rules for `benthepythondev00/rapidapi-apis-llms`. |
| [docs/context7-reference.md](docs/context7-reference.md) | Concise REST, hosted MCP, quota, and Context7 reference for coding agents (Claude Code, Cursor, VS Code, Windsurf, Codex). |
| [scripts/generate.py](scripts/generate.py) | Refreshes the index from the public RapidAPI hub GraphQL endpoint. No API key or login needed. |
| [tests/test_outputs.py](tests/test_outputs.py) | Offline checks for structure, links, pricing math, twin coverage and consistency with apis.json. |

## Quick start

Requirements: Python 3.9 or newer. The generator and tests use only the standard library.

```bash
git clone https://github.com/benthepythondev00/rapidapi-apis-llms.git
cd rapidapi-apis-llms
python3 -m unittest discover -s tests -v
python3 scripts/generate.py --check
```

`--check` fetches live public hub data for every id in `apis.json` and confirms that the committed index, pricing table, profile and all Markdown twins still match it. To refresh the snapshot:

```bash
python3 scripts/generate.py --write
python3 scripts/generate.py --verify-links
```

`--verify-links` requests every canonical `rapidapi.com/benthepythondev0/api/<slug>` page and fails if any does not return HTTP 200. The 2026-12-15 run checked every public listing.

The id list lives in `apis.json`. When a new listing is published, add its RapidAPI id to the seed file and run `--write --seed <path>` (the seed can be a `listings.json` inventory with `rapidapi.id` fields).

## MCP server (RapidAPI host)

RapidAPI exposes every public listing as an MCP tool through its hosted server at `https://mcp.rapidapi.com/` (Streamable HTTP). Send two headers: `x-api-host: <slug>.p.rapidapi.com` for the listing and `x-api-key: YOUR_RAPIDAPI_KEY` (a RapidAPI key subscribed to that listing; the free BASIC plan allows 10 requests a month).

```json
{"mcpServers":{"rapidapi-zillow-property-details":{"type":"http","url":"https://mcp.rapidapi.com/","headers":{"x-api-host":"zillow-detail-scraper1.p.rapidapi.com","x-api-key":"YOUR_RAPIDAPI_KEY"}}}}
```

Real estate listings with Official MCP Registry entries (Zillow detail, HotPads, PadMapper, Craigslist and combined US real estate): `io.github.benthepythondev00/rapidapi-zillow-property-details`, `io.github.benthepythondev00/rapidapi-padmapper-rentals`, `io.github.benthepythondev00/rapidapi-hotpads-rentals`, `io.github.benthepythondev00/rapidapi-craigslist-real-estate`, `io.github.benthepythondev00/rapidapi-us-real-estate`, `io.github.benthepythondev00/rapidapi-instagram-comments` and `io.github.benthepythondev00/rapidapi-meta-ad-library`. Tool names, config snippets, example prompts, sample results and pricing are in [agents.md](agents.md).

## How an agent uses this index

1. Read [llms.txt](llms.txt) for the curated entry points and the most subscribed APIs.
2. Pick an API and read its Markdown twin under [apis/](apis/), which carries the description, plan table, endpoint route and a cURL example.
3. Open the canonical rapidapi.com listing for the request body, query parameters, response schema and live examples.
4. Subscribe to a plan (BASIC is free), then send requests to `https://<slug>.p.rapidapi.com` with the headers `X-RapidAPI-Key` and `X-RapidAPI-Host`.

All canonical product links point to `rapidapi.com`. The index does not link the retired GitHub Pages host.

## Attribution and live products

Built and maintained by Ben (benthepythondev0). Start with the live provider profile and the most subscribed API:

- Provider profile: [rapidapi.com/user/benthepythondev0](https://rapidapi.com/user/benthepythondev0)
- SocialBlade Scraper: [rapidapi.com/benthepythondev0/api/socialblade-scraper](https://rapidapi.com/benthepythondev0/api/socialblade-scraper) returns SocialBlade statistics for YouTube, TikTok, Instagram and Twitch creators as JSON, with a free BASIC tier of 10 requests per month.
- Full catalog in JSON: [apis.json](apis.json)

## Notes on scope

- Plan prices, request quotas, subscription counts and endpoints are a snapshot of RapidAPI's public hub data. Run `python3 scripts/generate.py --write` to refresh them.
- Subscription counts on RapidAPI include the provider's own free subscription, so the count on each API is one higher than external subscribers.
- BASIC plans are hard capped. Paid plans are soft capped, so requests over the included monthly quota are billed at the plan's per-request rate.
- `llms.txt` is a community convention. Google Search's official guidance says AI text files are not needed for Search visibility, so the practical value here is clean Markdown and JSON for agents that fetch text instead of rendering HTML.
- This is an independent index generated from public RapidAPI data. It is not affiliated with or endorsed by RapidAPI.

## License

MIT. See [LICENSE](LICENSE).
