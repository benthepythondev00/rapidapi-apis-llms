# Context7 Reference: benthepythondev0 RapidAPI APIs and Hosted MCP

This reference documents how developers and AI coding agents authenticate, query, and connect via Model Context Protocol (MCP) to the 818 public RapidAPI APIs published by Ben ([benthepythondev0 on RapidAPI](https://rapidapi.com/user/benthepythondev0)). Every API runs on RapidAPI's gateway (`https://<slug>.p.rapidapi.com`), supports RapidAPI's hosted Streamable HTTP MCP server (`https://mcp.rapidapi.com/`), and includes a hard-capped free BASIC tier. Verified against the live catalog snapshot on 2026-12-25.

## What is this documentation library?

This Context7 library indexes the public documentation of `benthepythondev00/rapidapi-apis-llms`. It covers 818 public web-data APIs across 17 categories (Tools, Business, Social, Data, Jobs, eCommerce, Travel, Advertising, News, Search, Finance, and more), 837 documented endpoints, per-API Markdown twins under `apis/<slug>.md`, deep usage guides under `guides/`, and copy-paste MCP client configurations in `agents.md`.

Canonical product pages, live pricing, and interactive endpoint testers live on [rapidapi.com/user/benthepythondev0](https://rapidapi.com/user/benthepythondev0). This index is independent and is not affiliated with or endorsed by RapidAPI or any upstream data source.

## How do you authenticate and call a RapidAPI endpoint?

Every REST request targets `https://<slug>.p.rapidapi.com/<route>` and sends two required headers:

| Header | Value | Purpose |
| --- | --- | --- |
| `X-RapidAPI-Key` | `$RAPIDAPI_KEY` | Your RapidAPI key, subscribed to the target listing |
| `X-RapidAPI-Host` | `<slug>.p.rapidapi.com` | Selects the specific API host on the RapidAPI gateway |

Read `RAPIDAPI_KEY` from an environment variable. Never hardcode API keys in committed code.

### cURL example (SocialBlade Scraper)

```bash
curl -sS "https://socialblade-scraper.p.rapidapi.com/scrape" \
  -X POST \
  -H "Content-Type: application/json" \
  -H "X-RapidAPI-Key: $RAPIDAPI_KEY" \
  -H "X-RapidAPI-Host: socialblade-scraper.p.rapidapi.com" \
  -d '{"platform":"youtube","username":"mkbhd"}'
```

### Python example (standard library `urllib`)

```python
import json
import os
import urllib.request

API_HOST = "zillow-detail-scraper1.p.rapidapi.com"
URL = f"https://{API_HOST}/"

payload = json.dumps({
    "homes": [
        "https://www.zillow.com/homedetails/7706-Cloudberry-Cir-Austin-TX-78745/29503576_zpid/"
    ],
    "maxComparables": 0,
}).encode("utf-8")

req = urllib.request.Request(
    URL,
    data=payload,
    method="POST",
    headers={
        "Content-Type": "application/json",
        "X-RapidAPI-Key": os.environ["RAPIDAPI_KEY"],
        "X-RapidAPI-Host": API_HOST,
    },
)

with urllib.request.urlopen(req, timeout=45) as resp:
    data = json.loads(resp.read().decode("utf-8"))
print(len(data) if isinstance(data, list) else list(data.keys()))
```

### Node.js example (built-in `fetch`, Node 18+)

```javascript
const apiHost = "padmapper-rental-scraper.p.rapidapi.com";
const res = await fetch(`https://${apiHost}/`, {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": process.env.RAPIDAPI_KEY,
    "X-RapidAPI-Host": apiHost,
  },
  body: JSON.stringify({
    locations: ["san-francisco-ca"],
    maxListings: 5,
  }),
});

if (!res.ok) {
  throw new Error(`RapidAPI HTTP ${res.status}: ${await res.text()}`);
}
const rows = await res.json();
console.log(rows);
```

## How do you connect AI coding agents via RapidAPI Hosted MCP?

RapidAPI exposes every public listing as an MCP tool over Streamable HTTP at `https://mcp.rapidapi.com/`. No local server is required. Send two HTTP headers:

- `x-api-host`: `<slug>.p.rapidapi.com`
- `x-api-key`: `$RAPIDAPI_KEY`

Calling `tools/list` works without an API key and returns the exact tool name and JSON input schema. Calling `tools/call` requires a RapidAPI key subscribed to that listing.

### Claude Code

```bash
claude mcp add --transport http rapidapi-zillow-property-details https://mcp.rapidapi.com/ \
  --header "x-api-host: zillow-detail-scraper1.p.rapidapi.com" \
  --header "x-api-key: $RAPIDAPI_KEY"
```

### Cursor, Claude Desktop, VS Code, and Windsurf (`mcpServers`)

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

### Stdio-only MCP clients (`mcp-remote` bridge)

```bash
npx -y mcp-remote https://mcp.rapidapi.com/ \
  --header "x-api-host: padmapper-rental-scraper.p.rapidapi.com" \
  --header "x-api-key: $RAPIDAPI_KEY"
```

### Dedicated local Python MCP server for Real Estate

If you want all four core real estate scrapers (PadMapper, Zillow property details, Craigslist real estate, HotPads) under one local stdio server without configuring four remote endpoints, use [benthepythondev00/rapidapi-real-estate-mcp](https://github.com/benthepythondev00/rapidapi-real-estate-mcp).

## Which MCP servers are published in the Official MCP Registry?

Seven flagship listings have Official MCP Registry entries, verified with live `tools/call` runs in [agents.md](../agents.md):

| Official MCP Registry entry | MCP tool name(s) | `x-api-host` | Canonical RapidAPI listing |
| --- | --- | --- | --- |
| `io.github.benthepythondev00/rapidapi-zillow-property-details` | `Zillow_Detail_Scraper` | `zillow-detail-scraper1.p.rapidapi.com` | [Zillow Detail Scraper](https://rapidapi.com/benthepythondev0/api/zillow-detail-scraper1) |
| `io.github.benthepythondev00/rapidapi-padmapper-rentals` | `PadMapper_Rental_Scraper` | `padmapper-rental-scraper.p.rapidapi.com` | [PadMapper Rental Scraper](https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper) |
| `io.github.benthepythondev00/rapidapi-hotpads-rentals` | `Hotpads_Scraper` | `hotpads-rental-scraper.p.rapidapi.com` | [Hotpads Rental Scraper](https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper) |
| `io.github.benthepythondev00/rapidapi-craigslist-real-estate` | `Craigslist_Real_Estate_Scraper` | `craigslist-real-estate-scraper.p.rapidapi.com` | [Craigslist Real Estate Scraper](https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper) |
| `io.github.benthepythondev00/rapidapi-us-real-estate` | `Realtorcom`, `Zillow_Property_Details`, `Zillow_Search`, `Zillow_Rentals`, `HotPads_Rentals`, `PadMapper_Rentals`, `Apartmentscom_Rentals` | `us-real-estate-api-realtor-com-zillow-rentals.p.rapidapi.com` | [US Real Estate API](https://rapidapi.com/benthepythondev0/api/us-real-estate-api-realtor-com-zillow-rentals) |
| `io.github.benthepythondev00/rapidapi-instagram-comments` | `Instagram_Comments_Scraper` | `instagram-comments-scraper1.p.rapidapi.com` | [Instagram Comments Scraper](https://rapidapi.com/benthepythondev0/api/instagram-comments-scraper1) |
| `io.github.benthepythondev00/rapidapi-meta-ad-library` | `Meta_Ad_Library_Scraper_Facebook__Instagram_Ads` | `meta-ad-library-scraper.p.rapidapi.com` | [Meta Ad Library Scraper](https://rapidapi.com/benthepythondev0/api/meta-ad-library-scraper) |

## What are the most subscribed APIs in this catalog?

Top listings by subscriptions from the 2026-12-23 snapshot (see [pricing.md](../pricing.md) for the top 100 and [apis/](../apis/) for all 818 Markdown twins):

| API | `X-RapidAPI-Host` | Free BASIC | Cheapest paid plan | Markdown twin |
| --- | --- | --- | --- | --- |
| [SocialBlade Scraper](https://rapidapi.com/benthepythondev0/api/socialblade-scraper) | `socialblade-scraper.p.rapidapi.com` | 10 req/mo | PRO $19/mo (1,700 req) | [apis/socialblade-scraper.md](../apis/socialblade-scraper.md) |
| [TikTok Profile Scraper](https://rapidapi.com/benthepythondev0/api/tiktok-profile-scraper2) | `tiktok-profile-scraper2.p.rapidapi.com` | 10 req/mo | PRO $14.99/mo (2,600 req) | [apis/tiktok-profile-scraper2.md](../apis/tiktok-profile-scraper2.md) |
| [Instagram Profile Scraper](https://rapidapi.com/benthepythondev0/api/instagram-profile-scraper10) | `instagram-profile-scraper10.p.rapidapi.com` | 10 req/mo | PRO $19/mo (5,000 req) | [apis/instagram-profile-scraper10.md](../apis/instagram-profile-scraper10.md) |
| [Deezer API](https://rapidapi.com/benthepythondev0/api/deezer-scraper1) | `deezer-scraper1.p.rapidapi.com` | 10 req/mo | PRO $19/mo (4,292 req) | [apis/deezer-scraper1.md](../apis/deezer-scraper1.md) |
| [Instagram Posts Scraper](https://rapidapi.com/benthepythondev0/api/instagram-posts-scraper) | `instagram-posts-scraper.p.rapidapi.com` | 10 req/mo | PRO $19/mo (120 req) | [apis/instagram-posts-scraper.md](../apis/instagram-posts-scraper.md) |
| [Facebook Posts Scraper](https://rapidapi.com/benthepythondev0/api/facebook-posts-scraper2) | `facebook-posts-scraper2.p.rapidapi.com` | 4 req/mo | PRO $14.99/mo (260 req) | [apis/facebook-posts-scraper2.md](../apis/facebook-posts-scraper2.md) |
| [Job Search API](https://rapidapi.com/benthepythondev0/api/job-search-api-indeed-linkedin-reed-seek-and-ats-boards) | `job-search-api-indeed-linkedin-reed-seek-and-ats-boards.p.rapidapi.com` | 10 req/mo | PRO $19/mo (400 req) | [apis/job-search-api-indeed-linkedin-reed-seek-and-ats-boards.md](../apis/job-search-api-indeed-linkedin-reed-seek-and-ats-boards.md) |
| [LinkedIn Profile Scraper](https://rapidapi.com/benthepythondev0/api/linkedin-profile-scraper11) | `linkedin-profile-scraper11.p.rapidapi.com` | 10 req/mo | PRO $14.99/mo (3,380 req) | [apis/linkedin-profile-scraper11.md](../apis/linkedin-profile-scraper11.md) |
| [YouTube Channel Videos Scraper](https://rapidapi.com/benthepythondev0/api/youtube-channel-videos-scraper) | `youtube-channel-videos-scraper.p.rapidapi.com` | 10 req/mo | PRO $19/mo (5,900 req) | [apis/youtube-channel-videos-scraper.md](../apis/youtube-channel-videos-scraper.md) |
| [X (Twitter) Profile Scraper](https://rapidapi.com/benthepythondev0/api/x-twitter-profile-scraper) | `x-twitter-profile-scraper.p.rapidapi.com` | 10 req/mo | PRO $9.99/mo (1,950 req) | [apis/x-twitter-profile-scraper.md](../apis/x-twitter-profile-scraper.md) |

## How do pricing, quotas, and error handling work?

- **Free BASIC tier:** Every one of the 818 listings offers a `$0/month` BASIC plan (typically 10 requests/month) with a **hard cap**, so requests stop at the quota instead of billing overages.
- **Paid plans (PRO, ULTRA, MEGA):** Paid tiers use **soft limits**. Requests beyond the included monthly quota are billed at the plan's per-request overage rate shown on the RapidAPI pricing tab.
- **Per-call limits:** Always pass `maxResults`, `maxListings`, or bounded input arrays so scripts do not consume more items or requests than intended.
- **HTTP status codes:** `401`/`403` means the RapidAPI key is missing or not subscribed to that specific listing; `429` means rate or monthly quota exceeded (back off before retrying); `404` or an empty array means the target profile, post, or property was not found.

## How do you query this library in Context7?

Add Context7 to your coding agent (Claude Code, Cursor, VS Code, Codex, or OpenCode):

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp"]
    }
  }
}
```

Then ask your coding agent to pull live snippets from `/benthepythondev00/rapidapi-apis-llms` (for example: "Use context7 `/benthepythondev00/rapidapi-apis-llms` to write a Python client for `zillow-detail-scraper1`").

## Frequently asked questions

### Does one RapidAPI key work across all 818 listings?

Yes. Your account uses one `X-RapidAPI-Key`, but you must click Subscribe (free BASIC or paid) on each individual listing before calling its `X-RapidAPI-Host`.

### Do I need cookies or logins for Zillow, Instagram, TikTok, or LinkedIn?

No. Every scraper in this catalog fetches public pages and returns structured JSON without requiring your personal login, browser cookies, or separate proxy service.

### Where are live prices and schemas verified?

Open the canonical listing URL (`https://rapidapi.com/benthepythondev0/api/<slug>`) for live pricing, request parameters, and response schemas. You can also refresh this repository locally with `python3 scripts/generate.py --check`.
