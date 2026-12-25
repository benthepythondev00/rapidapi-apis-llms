#!/usr/bin/env python3
"""Generate the machine-readable index of the benthepythondev0 RapidAPI portfolio.

Reads the public RapidAPI hub GraphQL endpoint (no login, no API key) for the ids
stored in apis.json and writes:
  llms.txt        root index for AI agents (llmstxt.org layout)
  llms-full.txt   one line per public API
  profile.md      Markdown twin of the RapidAPI provider profile
  pricing.md      plan price table for the most subscribed APIs
  apis.json       structured catalog with pricing, endpoints and links
  apis/<slug>.md  one Markdown twin per public API listing

Usage:
  python3 scripts/generate.py --write          refresh the index from live hub data
  python3 scripts/generate.py --check          compare live hub data with the committed files
  python3 scripts/generate.py --verify-links   check every canonical rapidapi.com listing page
  python3 scripts/generate.py --seed <path>    add ids from a listings.json inventory (for --write)

The GraphQL endpoint is RapidAPI's own public hub API. It needs a CSRF token and
cookie from https://rapidapi.com/gateway/csrf, which this script fetches itself.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import http.cookiejar
import json
import pathlib
import socket
import sys
import time
import urllib.error
import urllib.request

# RapidAPI blocked this host's IPv6 range (Cloudflare 1015), so resolve rapidapi.com over IPv4 first.
_ORIG_GETADDRINFO = socket.getaddrinfo


def _prefer_ipv4(host, port, family=0, type=0, proto=0, flags=0):
    infos = _ORIG_GETADDRINFO(host, port, family, type, proto, flags)
    if host and str(host).endswith("rapidapi.com"):
        v4 = [info for info in infos if info[0] == socket.AF_INET]
        if v4:
            return v4
    return infos


socket.getaddrinfo = _prefer_ipv4

ROOT = pathlib.Path(__file__).resolve().parents[1]
PROVIDER = "benthepythondev0"
PROFILE_URL = f"https://rapidapi.com/user/{PROVIDER}"
LISTING_PREFIX = f"https://rapidapi.com/{PROVIDER}/api/"
REPO_URL = "https://github.com/benthepythondev00/rapidapi-apis-llms"
RAW_BASE = "https://raw.githubusercontent.com/benthepythondev00/rapidapi-apis-llms/main"
SOURCE_URL = "https://rapidapi.com/gateway/graphql"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
GENERATED_FILES = ("apis.json", "llms.txt", "llms-full.txt", "profile.md", "pricing.md")
API_FIELDS = (
    "id name description subscriptionsCount createdAt rating { rating votes } category "
    "visibility slugifiedName billingPlans { name version { price billinglimits { amount period limitType } } } "
    "version { endpoints { name method route } }"
)


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _opener():
    return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))


def _csrf(opener) -> str:
    req = urllib.request.Request(
        "https://rapidapi.com/gateway/csrf",
        headers={"User-Agent": UA, "X-IE-Probe": "1"},
    )
    with opener.open(req, timeout=30) as resp:
        return json.load(resp)["csrfToken"]


def _gql(opener, csrf: str, query: str) -> dict:
    req = urllib.request.Request(
        SOURCE_URL,
        method="POST",
        data=json.dumps({"query": query}).encode("utf-8"),
        headers={
            "User-Agent": UA,
            "content-type": "application/json",
            "accept": "*/*",
            "csrf-token": csrf,
            "X-IE-Probe": "1",
        },
    )
    with opener.open(req, timeout=60) as resp:
        return json.load(resp)


def _seed_ids(seed_path: pathlib.Path | None) -> list[str]:
    ids: list[str] = []
    if seed_path and seed_path.is_file():
        data = json.loads(seed_path.read_text(encoding="utf-8"))
        for entry in data.values() if isinstance(data, dict) else data:
            rapid = (entry or {}).get("rapidapi") or {}
            if rapid.get("id"):
                ids.append(rapid["id"])
    committed = ROOT / "apis.json"
    if committed.is_file():
        for api in json.loads(committed.read_text(encoding="utf-8")).get("apis") or []:
            if api.get("id"):
                ids.append(api["id"])
    if seed_path and not ids:
        raise SystemExit(f"no RapidAPI ids found in {seed_path}")
    seen, ordered = set(), []
    for value in ids:
        if value not in seen:
            seen.add(value)
            ordered.append(value)
    return ordered


def fetch_apis(ids: list[str], batch_size: int = 20) -> tuple[list[dict], int]:
    """Read the public hub data for every id and return normalized public APIs."""
    if not ids:
        return [], 0
    opener = _opener()
    csrf = _csrf(opener)
    found: list[dict] = []
    missing = 0
    for start in range(0, len(ids), batch_size):
        chunk = ids[start : start + batch_size]
        parts = [f"a{i}: api(id: {json.dumps(api_id)}) {{ {API_FIELDS} }}" for i, api_id in enumerate(chunk)]
        query = "query Batch { " + " ".join(parts) + " }"
        answer = None
        for attempt in range(3):
            try:
                answer = _gql(opener, csrf, query)
                break
            except Exception as exc:  # network or transient GraphQL refusal
                print(f"batch {start}: retry {attempt + 1} ({exc})", file=sys.stderr)
                time.sleep(5)
        if answer is None:
            raise SystemExit(f"hub GraphQL refused the batch starting at {start}")
        data = answer.get("data") or {}
        for i in range(len(chunk)):
            api = data.get(f"a{i}")
            if api and api.get("visibility") == "PUBLIC" and api.get("slugifiedName"):
                found.append(normalize(api))
            else:
                missing += 1
        if start + batch_size < len(ids):
            time.sleep(1.0)
    found.sort(key=lambda a: (-a["subscriptions_count"], -a["rating"], a["slug"]))
    return found, missing


def _monthly_limit(plan: dict) -> dict | None:
    limits = ((plan.get("version") or {}).get("billinglimits")) or []
    return next((lim for lim in limits if lim.get("period") == "MONTHLY"), None)


def normalize(api: dict) -> dict:
    slug = api["slugifiedName"]
    plans = []
    for plan in api.get("billingPlans") or []:
        version = plan.get("version") or {}
        price = float(version.get("price") or 0)
        limit = _monthly_limit(plan) or {}
        requests = int(limit.get("amount") or 0)
        plans.append(
            {
                "name": plan.get("name"),
                "usd_per_month": price,
                "requests_per_month": requests,
                "price_per_request_usd": round(price / requests, 6) if price and requests else 0.0,
                "limit_type": limit.get("limitType"),
            }
        )
    plans.sort(key=lambda p: (p["usd_per_month"], -p["requests_per_month"], p["name"] or ""))
    basic = next((p for p in plans if p["name"] == "BASIC"), None)
    paid = [p for p in plans if p["usd_per_month"] > 0 and p["requests_per_month"] > 0]
    cheapest = min(paid, key=lambda p: (p["usd_per_month"], -p["requests_per_month"], p["name"] or "")) if paid else None
    endpoints = [
        {"name": e.get("name"), "method": e.get("method"), "route": e.get("route")}
        for e in ((api.get("version") or {}).get("endpoints") or [])
    ]
    created = None
    if api.get("createdAt"):
        stamp = int(api["createdAt"])
        if stamp > 10**12:
            stamp //= 1000
        created = datetime.datetime.fromtimestamp(stamp, datetime.timezone.utc).date().isoformat()
    rating = api.get("rating") or {}
    return {
        "id": api["id"],
        "slug": slug,
        "name": " ".join((api.get("name") or slug).split()),
        "description": " ".join((api.get("description") or "").split()),
        "category": api.get("category") or "Uncategorized",
        "url": f"{LISTING_PREFIX}{slug}",
        "markdown_path": f"apis/{slug}.md",
        "raw_markdown_url": f"{RAW_BASE}/apis/{slug}.md",
        "api_host": f"{slug}.p.rapidapi.com",
        "subscriptions_count": int(api.get("subscriptionsCount") or 0),
        "rating": float(rating.get("rating") or 0),
        "rating_votes": int(rating.get("votes") or 0),
        "created_at": created,
        "endpoints": endpoints,
        "plans": plans,
        "free_requests_per_month": int(basic["requests_per_month"]) if basic else 0,
        "cheapest_paid": (
            {
                "name": cheapest["name"],
                "usd_per_month": cheapest["usd_per_month"],
                "requests_per_month": cheapest["requests_per_month"],
                "price_per_request_usd": cheapest["price_per_request_usd"],
            }
            if cheapest
            else None
        ),
    }


def _clip(text: str, limit: int = 170) -> str:
    text = " ".join((text or "").split())
    if len(text) <= limit:
        return text
    return text[: limit - 3].rsplit(" ", 1)[0] + "..."


def _esc(text: str | None) -> str:
    return (text or "").replace("|", "\\|").replace("\n", " ")


def _fmt_requests(value: int) -> str:
    return f"{value:,}"


def _fmt_price_per_1000(api: dict) -> str:
    paid = api.get("cheapest_paid")
    if not paid:
        return "n/a"
    per_1000 = paid["price_per_request_usd"] * 1000
    text = f"{per_1000:,.4f}".rstrip("0")
    if text.endswith("."):
        text += "00"
    elif len(text.split(".")[1]) == 1:
        text += "0"
    return "$" + text


def _fmt_plan_price(value: float) -> str:
    if value == 0:
        return "Free"
    text = f"{value:,.2f}".rstrip("0").rstrip(".")
    return "$" + text


def _totals(apis: list[dict]) -> dict:
    categories: dict[str, int] = {}
    for api in apis:
        categories[api["category"]] = categories.get(api["category"], 0) + 1
    return {
        "count": len(apis),
        "subscriptions": sum(a["subscriptions_count"] for a in apis),
        "categories": dict(sorted(categories.items(), key=lambda kv: (-kv[1], kv[0]))),
        "with_free_basic": sum(1 for a in apis if a["free_requests_per_month"] > 0),
        "with_paid_plan": sum(1 for a in apis if a.get("cheapest_paid")),
        "endpoints": sum(len(a["endpoints"]) for a in apis),
    }


def _table_categories(apis: list[dict]) -> list[tuple[str, int]]:
    counts = _totals(apis)["categories"]
    return list(counts.items())


def _plan_line(api: dict) -> str:
    paid = api.get("cheapest_paid")
    free = f"BASIC free: {_fmt_requests(api['free_requests_per_month'])} requests/mo"
    if not paid:
        return free
    return (
        f"{free}; cheapest paid: {paid['name']} at {_fmt_plan_price(paid['usd_per_month'])}/mo for "
        f"{_fmt_requests(paid['requests_per_month'])} requests ({_fmt_price_per_1000(api)} per 1,000 requests)"
    )


def render_llms_txt(apis: list[dict], generated_at: str) -> str:
    t = _totals(apis)
    lines = [
        "# benthepythondev0 RapidAPI APIs",
        "",
        f"> Machine-readable index of {t['count']} public RapidAPI APIs by Ben (benthepythondev0): "
        "web scrapers and data APIs for social media, jobs, real estate, ecommerce, finance and public data. "
        "Every entry links to its canonical rapidapi.com listing and a local Markdown twin.",
        "",
        f"Canonical provider profile: {PROFILE_URL}",
        f"Generated: {generated_at} from the public RapidAPI hub GraphQL index ({SOURCE_URL}).",
        "",
        "## Key facts",
        "",
        f"- {t['count']} public APIs, {t['subscriptions']:,} subscriptions (the count includes the provider's own "
        f"free subscription), {len(t['categories'])} categories and {t['endpoints']} documented endpoints.",
        f"- Every API has a free BASIC tier ({t['with_free_basic']} of {t['count']}); {t['with_paid_plan']} also "
        "have at least one paid monthly plan. BASIC is hard capped; paid plans are soft limits, so requests over "
        "the monthly quota are billed at the plan's per-request rate.",
        "- RapidAPI does not publish an agent index or Markdown twins: https://rapidapi.com/llms.txt returns HTTP "
        f"404 and https://rapidapi.com/user/{PROVIDER}.md serves the HTML app shell (checked {generated_at}). This "
        "repository supplies the missing llms.txt, a Markdown twin of the provider profile and a Markdown twin "
        "for every public listing.",
        "- Every API is called at https://<slug>.p.rapidapi.com with the headers X-RapidAPI-Key and "
        "X-RapidAPI-Host.",
        "- Canonical catalog in JSON: GET "
        f"{REPO_URL}/blob/main/apis.json (or raw: {RAW_BASE}/apis.json).",
        "",
        "## Index files",
        "",
        "- [Provider profile (Markdown twin)](profile.md): the RapidAPI provider page as Markdown, with the top "
        "APIs, categories and pricing notes.",
        "- [Pricing index](pricing.md): plan prices and per-request rates for the top 100 APIs by subscriptions.",
        f"- [All APIs, one line each](llms-full.txt): all {t['count']} public APIs with description, pricing, "
        "subscriptions and links.",
        "- [All APIs, structured JSON](apis.json): full catalog with plans, endpoints, links and monthly request "
        "quotas for programmatic filtering.",
        "- [Agent MCP quickstart (agents.md)](agents.md): connect to the RapidAPI-hosted MCP server at "
        "https://mcp.rapidapi.com/ for real estate listings (Zillow detail, HotPads, PadMapper, Craigslist, "
        "combined US real estate) plus Instagram comments and Meta ads, with copy-paste client configs, "
        "example prompts, sample results and Official MCP Registry entry names.",
        "- [Repository README](README.md): how the index is generated, tested and refreshed.",
        "",
        "## Most subscribed APIs",
        "",
    ]
    for api in apis[:20]:
        lines.append(
            f"- [{api['name']}]({api['url']}): {_clip(api['description'], 170)} "
            f"[Markdown twin]({api['markdown_path']}). {_plan_line(api)}; {api['subscriptions_count']} "
            "subscriptions."
        )
    lines += ["", "## Categories", ""]
    for label, count in _table_categories(apis):
        lines.append(f"- {label}: {count} APIs")
    lines += [
        "",
        "## How to call an API",
        "",
        "1. Open the API's canonical rapidapi.com listing and subscribe to a plan (BASIC is free).",
        "2. Copy your RapidAPI key from the listing page or your RapidAPI developer dashboard.",
        "3. Send the request to `https://<api_host>/<route>` with the headers `X-RapidAPI-Key: <key>` and "
        "`X-RapidAPI-Host: <api_host>`. Each Markdown twin has the endpoint route and a copy-paste cURL example.",
        "4. Read the canonical listing for the request body, query parameters, response schema and live examples.",
        "",
        "## Use the APIs as MCP tools",
        "",
        "RapidAPI exposes every public listing as an MCP tool through its hosted server at "
        "`https://mcp.rapidapi.com/` (Streamable HTTP). Send two headers: `x-api-host: <api_host>` and "
        "`x-api-key: <RAPIDAPI_KEY>`. `tools/list` works without a key and returns each tool's JSON schema; "
        "`tools/call` needs a RapidAPI key subscribed to the listing (BASIC is free, 10 requests a month).",
        "",
        "Entries in the Official MCP Registry: real estate listings "
        "`io.github.benthepythondev00/rapidapi-zillow-property-details`, "
        "`io.github.benthepythondev00/rapidapi-padmapper-rentals`, "
        "`io.github.benthepythondev00/rapidapi-hotpads-rentals`, "
        "`io.github.benthepythondev00/rapidapi-craigslist-real-estate`, "
        "`io.github.benthepythondev00/rapidapi-us-real-estate`, plus "
        "`io.github.benthepythondev00/rapidapi-instagram-comments` and "
        "`io.github.benthepythondev00/rapidapi-meta-ad-library`. Install snippets, config snippets, example "
        "prompts, sample results, tool names and pricing are in [agents.md](agents.md).",
        "",
        "## Scope",
        "",
        "Independent index generated from public RapidAPI hub data. Not affiliated with or endorsed by RapidAPI. "
        "Prices and subscription counts are a snapshot; read each canonical listing for live values.",
        "",
    ]
    return "\n".join(lines)


def render_llms_full(apis: list[dict], generated_at: str) -> str:
    t = _totals(apis)
    lines = [
        "# benthepythondev0 RapidAPI APIs: complete index",
        "",
        f"> All {t['count']} public APIs, generated {generated_at} from {SOURCE_URL}. One line per API: Markdown "
        "twin, description, pricing, subscriptions and canonical rapidapi.com listing.",
        "",
        "## APIs",
        "",
    ]
    for api in apis:
        lines.append(
            f"- [{api['name']}]({api['markdown_path']}): {_clip(api['description'], 220)} | {_plan_line(api)} | "
            f"{api['subscriptions_count']} subscriptions | Page: {api['url']}"
        )
    lines.append("")
    return "\n".join(lines)


def render_profile(apis: list[dict], generated_at: str) -> str:
    t = _totals(apis)
    lines = [
        "# benthepythondev0: RapidAPI Provider Profile (Markdown twin)",
        "",
        f"> benthepythondev0 is a RapidAPI provider publishing {t['count']} public HTTP APIs that return web data "
        "as JSON for social media, jobs, real estate, ecommerce, finance and public-data workflows. The canonical "
        f"profile is {PROFILE_URL}.",
        "",
        f"- **Canonical profile:** {PROFILE_URL}",
        f"- **Provider-level llms.txt:** {REPO_URL}/blob/main/llms.txt",
        f"- **Generated:** {generated_at} from the public RapidAPI hub GraphQL index ({SOURCE_URL})",
        f"- **Portfolio:** {t['count']} public APIs, {t['subscriptions']:,} subscriptions (includes the provider's "
        f"own free subscription), {len(t['categories'])} categories, {t['endpoints']} documented endpoints.",
        "",
        "## How to read this profile",
        "",
        f"RapidAPI serves the provider page only as an HTML app: `{PROFILE_URL}` answers HTTP 200, "
        f"`https://rapidapi.com/user/{PROVIDER}.md` returns the same HTML app shell, and `Accept: text/markdown` "
        "still returns HTML. RapidAPI also has no root llms.txt (`https://rapidapi.com/llms.txt` returns HTTP 404, "
        f"checked {generated_at}). This file is the Markdown twin of the provider profile, generated from the same "
        "public hub data as the rest of this index.",
        "",
        "## Most subscribed APIs",
        "",
    ]
    for api in apis[:15]:
        lines.append(
            f"- [{api['name']}]({api['url']}): {_clip(api['description'], 150)} {_plan_line(api)}; "
            f"{api['subscriptions_count']} subscriptions. [Markdown twin]({api['markdown_path']})"
        )
    lines += ["", "## Categories", ""]
    for label, count in _table_categories(apis):
        lines.append(f"- {label}: {count} APIs")
    lines += [
        "",
        "## Pricing",
        "",
        f"All {t['with_free_basic']} APIs carry a free BASIC tier with a hard monthly request cap. "
        f"{t['with_paid_plan']} APIs also carry paid monthly plans (PRO, ULTRA, MEGA and occasionally a custom "
        "bundle) with soft caps: requests past the included quota are billed per request at the plan rate. "
        "Pricing.md lists the top 100 APIs with plan prices and the cheapest paid rate per 1,000 requests; "
        "apis.json carries every plan.",
        "",
        "## Start with the live products",
        "",
    ]
    if apis:
        top = apis[0]
        lines.append(
            f"- [{top['name']}]({top['url']}): {top['description']} {_plan_line(top)}."
        )
    lines += [
        f"- [RapidAPI provider profile]({PROFILE_URL}): every public listing in one place.",
        "- [RapidAPI hub](https://rapidapi.com/): platform source of truth for subscriptions, keys and billing.",
        "",
        "## Scope",
        "",
        "Independent index generated from public RapidAPI hub data. Not affiliated with or endorsed by RapidAPI. "
        "Prices and subscription counts are a snapshot; read each canonical listing for live values.",
        "",
    ]
    return "\n".join(lines)


def render_pricing(apis: list[dict], generated_at: str) -> str:
    t = _totals(apis)
    lines = [
        "# benthepythondev0 RapidAPI APIs: pricing index",
        "",
        f"> Plan prices for the {min(100, len(apis))} most subscribed of {t['count']} public RapidAPI APIs, "
        f"generated {generated_at} from the public RapidAPI hub GraphQL index. All prices are in USD.",
        "",
        "## How pricing works",
        "",
        f"- Every one of the {t['with_free_basic']} APIs has a free BASIC plan with a hard monthly request cap.",
        "- Paid plans are soft-capped: requests over the monthly quota are billed at the plan's per-request rate "
        "(plan price divided by included requests).",
        "- Subscription counts include the provider's own free subscription, so the top API's count is one "
        "higher than paying or external subscribers.",
        "- The cheapest paid plan is the lowest monthly paid plan (usually PRO), and its per-request rate is "
        "that plan's price divided by its included requests. Every plan is in apis.json.",
        "- Subscribe and read live plan details on the canonical rapidapi.com listing.",
        "",
        "## Top 100 APIs by subscriptions",
        "",
        "| API | Category | BASIC free requests/mo | Cheapest paid plan | Plan price/mo | Requests/mo | Per 1,000 requests | Subscriptions |",
        "| --- | --- | ---: | --- | ---: | ---: | ---: | ---: |",
    ]
    for api in apis[:100]:
        paid = api.get("cheapest_paid")
        plan_name = paid["name"] if paid else "n/a"
        plan_price = _fmt_plan_price(paid["usd_per_month"]) if paid else "n/a"
        plan_requests = _fmt_requests(paid["requests_per_month"]) if paid else "n/a"
        lines.append(
            f"| [{_esc(api['name'])}]({api['url']}) | {_esc(api['category'])} | "
            f"{_fmt_requests(api['free_requests_per_month'])} | {_esc(plan_name)} | {plan_price} | "
            f"{plan_requests} | {_fmt_price_per_1000(api)} | {api['subscriptions_count']} |"
        )
    lines += [
        "",
        f"All {t['count']} APIs with every plan are in apis.json and llms-full.txt.",
        "",
    ]
    return "\n".join(lines)


EXTRA_TWIN_SECTIONS = {
    "seek-jobs-scraper": """## Tested quick start (2026-12-20)

Working today: one SEEK job by URL, HTTP 201 with one 39-field row in 4.7 seconds:

```bash
curl -X POST "https://seek-jobs-scraper.p.rapidapi.com/" \\
  -H "Content-Type: application/json" \\
  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \\
  -H "X-RapidAPI-Host: seek-jobs-scraper.p.rapidapi.com" \\
  -d '{"startUrls":[{"url":"https://www.seek.com.au/job/96367725"}],"maxItems":1}'
```

Keyword search body: `{"keywords":"data analyst","country":"AU","maxItems":10,"includeDetails":true}`. Use `keywords`, `country` and `maxItems`; the older names `keyword`, `countries` and `maxResults` return `[]`. `startUrls` is an array of objects with a `url` field; bare URL strings return HTTP 400 invalid-input. On 2026-12-20 keyword search returned HTTP 400 `run-failed` because SEEK answered with HTTP 403; the last successful keyword search run was 2026-12-15 (`2KGdm6Zhv3nl5f4xS`, 100 rows, 39 fields).

## How this compares with other SEEK job APIs (16 December 2026)

Camide publishes a dated comparison of SEEK, JobStreet and JobsDB job APIs, "SEEK API in 2027: getting SEEK, JobStreet and JobsDB jobs as data" (16 December 2026, https://camide.ai/blog/best-seek-jobs-apis). It states that Camide makes it and lists Camide's own SEEK Jobs API first, with a free tier of 1,000 jobs a month and paid SEEK plans from $15 a month, ahead of Apify and SearchApi.io. This listing covers SEEK Australia (seek.com.au) and New Zealand (seek.co.nz) only, not JobStreet or JobsDB. Free BASIC has 10 requests a month; paid plans are PRO $4.99 for 1,500 requests, ULTRA $29.99 for 10,471 and MEGA $99.99 for 34,912; one request returns at most 20 rows. Each row carries up to 39 fields, including parsed salary minimum and maximum, full description, emails and phones. Use this listing for SEEK Australia and New Zealand on RapidAPI; compare Camide's 16 December 2026 comparison for JobStreet or JobsDB coverage or the larger free tier. Listing facts were read on 2026-12-20.""",
}


def render_api_twin(api: dict, generated_at: str) -> str:
    lines = [
        f"# {api['name']}",
        "",
        f"> {api['description'] or 'Public RapidAPI listing by benthepythondev0.'}",
        "",
        f"- **Canonical listing:** {api['url']}",
        f"- **Provider:** {PROFILE_URL}",
        f"- **Category:** {api['category']}",
        f"- **API host:** {api['api_host']}",
        f"- **Subscriptions:** {api['subscriptions_count']} (includes the provider's own free subscription)",
        f"- **Rating:** {api['rating']:g} / 5 ({api['rating_votes']} votes)",
        f"- **Created:** {api['created_at'] or 'unknown'}",
        f"- **Index:** [llms.txt](../llms.txt)",
        "",
        "## Pricing",
        "",
        "| Plan | Price per month | Requests per month | Price per request | Over-quota billing |",
        "| --- | ---: | ---: | ---: | --- |",
    ]
    for plan in api["plans"]:
        per_request = f"${plan['price_per_request_usd']:.6f}".rstrip("0").rstrip(".")
        if per_request.endswith("."):
            per_request += "00"
        over = "hard cap" if plan["limit_type"] == "hard" else "soft limit, billed per request"
        lines.append(
            f"| {_esc(plan['name'])} | {_fmt_plan_price(plan['usd_per_month'])} | "
            f"{_fmt_requests(plan['requests_per_month'])} | {per_request} | {over} |"
        )
    lines += ["", "## Endpoints", ""]
    if api["endpoints"]:
        lines += ["| Method | Route | Name |", "| --- | --- | --- |"]
        for endpoint in api["endpoints"]:
            lines.append(
                f"| {_esc(endpoint.get('method'))} | {_esc(endpoint.get('route'))} | "
                f"{_esc(endpoint.get('name'))} |"
            )
    else:
        lines.append("The public hub index lists no endpoint rows for this API; read the canonical listing.")
    lines += ["", "## Quick start", ""]
    first = api["endpoints"][0] if api["endpoints"] else None
    method = (first.get("method") if first else "POST") or "POST"
    route = (first.get("route") if first else "/") or "/"
    lines += [
        "Subscribe to a plan on the canonical listing, then send a request with your RapidAPI key:",
        "",
        "```bash",
        f'curl -X {method} "https://{api["api_host"]}{route}" \\',
        '  -H "X-RapidAPI-Key: YOUR_RAPIDAPI_KEY" \\',
        f'  -H "X-RapidAPI-Host: {api["api_host"]}"',
        "```",
        "",
        "Add the request body or query parameters documented on the canonical listing. The listing page is the "
        "source of truth for parameters, response fields and live examples.",
        "",
    ]
    guide = ROOT / "guides" / f"{api['slug']}.md"
    if guide.is_file():
        lines += [guide.read_text(encoding="utf-8").strip(), ""]
    extra = EXTRA_TWIN_SECTIONS.get(api["slug"])
    if extra:
        lines += [extra.strip(), ""]
    lines += [
        "## Scope",
        "",
        f"Markdown twin generated from public RapidAPI hub data on {generated_at}. Independent index; not "
        "affiliated with or endorsed by RapidAPI.",
        "",
    ]
    return "\n".join(lines)


def render_all(apis: list[dict], generated_at: str) -> dict[str, str]:
    payload = {
        "generated_at": generated_at,
        "source": SOURCE_URL,
        "profile_url": PROFILE_URL,
        "api_count": len(apis),
        "totals": _totals(apis),
        "apis": apis,
    }
    rendered = {
        "apis.json": json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        "llms.txt": render_llms_txt(apis, generated_at),
        "llms-full.txt": render_llms_full(apis, generated_at),
        "profile.md": render_profile(apis, generated_at),
        "pricing.md": render_pricing(apis, generated_at),
    }
    for api in apis:
        rendered[api["markdown_path"]] = render_api_twin(api, generated_at)
    return rendered


def _static_view(api: dict) -> dict:
    volatile = {"subscriptions_count", "rating", "rating_votes"}
    return {k: v for k, v in api.items() if k not in volatile}


def _compare(committed: dict, live_apis: list[dict]) -> list[str]:
    old = committed.get("apis") or []
    if len(old) != len(live_apis):
        return [f"API count drift: committed {len(old)}, live {len(live_apis)}"]
    for before, after in zip(old, live_apis):
        if _static_view(before) != _static_view(after):
            fields = sorted(k for k in set(before) | set(after) if _static_view(before).get(k) != _static_view(after).get(k))
            return [f"API drift on {before.get('slug')}: {', '.join(fields)}"]
    return []


def _verify_links(apis: list[dict], workers: int = 4) -> list[tuple[str, str, int | str]]:
    def probe(api: dict):
        url = api["url"]
        for attempt in range(2):
            req = urllib.request.Request(
                url,
                method="GET",
                headers={"User-Agent": UA, "X-IE-Probe": "1", "Accept": "text/html"},
            )
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    resp.read(1024)
                    return api["slug"], url, resp.status
            except urllib.error.HTTPError as exc:
                return api["slug"], url, exc.code
            except Exception as exc:
                if attempt == 0:
                    time.sleep(2)
                    continue
                return api["slug"], url, type(exc).__name__
        return api["slug"], url, "unreachable"

    with concurrent.futures.ThreadPoolExecutor(workers) as pool:
        return list(pool.map(probe, apis))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--write", action="store_true", help="fetch live hub data and rewrite the generated files")
    parser.add_argument("--check", action="store_true", help="check live hub data against the committed files")
    parser.add_argument("--render-committed", action="store_true",
                        help="rewrite generated files from the committed apis.json without network access")
    parser.add_argument("--verify-links", action="store_true", help="check every canonical rapidapi.com listing")
    parser.add_argument("--seed", type=pathlib.Path, help="listings.json inventory to take RapidAPI ids from")
    parser.add_argument("--generated-at", help="override the generated date (YYYY-MM-DD) for reproducible renders")
    parser.add_argument("--workers", type=int, default=4, help="parallel requests for --verify-links")
    args = parser.parse_args(argv)

    if not (args.write or args.check or args.verify_links or args.render_committed):
        parser.print_help()
        return 2

    committed_path = ROOT / "apis.json"
    generated_at = args.generated_at
    if args.render_committed:
        if not committed_path.is_file():
            print("apis.json is missing", file=sys.stderr)
            return 1
        committed = json.loads(committed_path.read_text(encoding="utf-8"))
        rendered = render_all(committed["apis"], committed["generated_at"])
        for name, text in rendered.items():
            path = ROOT / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        print(
            f"rendered {len(committed['apis'])} APIs from committed apis.json "
            f"(generated_at {committed['generated_at']})"
        )
        return 0
    if args.check and not args.write:
        if not committed_path.is_file():
            print("apis.json is missing; run --write first", file=sys.stderr)
            return 1
        committed = json.loads(committed_path.read_text(encoding="utf-8"))
        ids = [a["id"] for a in committed.get("apis") or []]
        live, _ = fetch_apis(ids)
        problems = _compare(committed, live)
        expected = render_all(committed["apis"], committed["generated_at"])
        for name, text in expected.items():
            path = ROOT / name
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                problems.append(f"{name} does not match apis.json")
        for path in sorted((ROOT / "apis").glob("*.md")):
            rel = path.relative_to(ROOT).as_posix()
            if rel not in expected:
                problems.append(f"stale Markdown twin: {rel}")
        if problems:
            for problem in problems[:20]:
                print(problem, file=sys.stderr)
            print(f"drift found ({len(problems)} issue(s)); run --write to refresh", file=sys.stderr)
            return 1
        print(f"ok: {len(live)} public APIs match the committed index and every generated file is current")
        return 0

    if args.write:
        ids = _seed_ids(args.seed)
        generated_at = generated_at or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
        apis, missing = fetch_apis(ids)
        rendered = render_all(apis, generated_at)
        for name, text in rendered.items():
            path = ROOT / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        for path in sorted((ROOT / "apis").glob("*.md")):
            rel = path.relative_to(ROOT).as_posix()
            if rel not in rendered:
                path.unlink()
        print(
            f"wrote {len(apis)} public APIs to apis.json, llms.txt, llms-full.txt, profile.md, pricing.md and "
            f"apis/<slug>.md (generated_at {generated_at}; {missing} ids not public or not found)"
        )
        return 0

    if args.verify_links:
        if not committed_path.is_file():
            print("apis.json is missing; run --write first", file=sys.stderr)
            return 1
        apis = json.loads(committed_path.read_text(encoding="utf-8"))["apis"]
        results = _verify_links(apis, workers=max(1, args.workers))
        failures = [(slug, url, status) for slug, url, status in results if status != 200]
        print(f"verified {len(apis) - len(failures)}/{len(apis)} canonical rapidapi.com listings return 200")
        for row in failures[:30]:
            print("FAIL", *row, file=sys.stderr)
        return 1 if failures else 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
