import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import generate  # noqa: E402


class RapidApiIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payload = json.loads((ROOT / "apis.json").read_text(encoding="utf-8"))
        cls.apis = cls.payload["apis"]
        cls.llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
        cls.full = (ROOT / "llms-full.txt").read_text(encoding="utf-8")
        cls.profile = (ROOT / "profile.md").read_text(encoding="utf-8")
        cls.pricing = (ROOT / "pricing.md").read_text(encoding="utf-8")
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_metadata_and_count(self):
        self.assertEqual(self.payload["profile_url"], "https://rapidapi.com/user/benthepythondev0")
        self.assertEqual(self.payload["api_count"], len(self.apis))
        self.assertGreaterEqual(len(self.apis), 700)
        self.assertEqual(self.payload["totals"]["count"], len(self.apis))
        self.assertEqual(
            self.payload["totals"]["subscriptions"],
            sum(a["subscriptions_count"] for a in self.apis),
        )

    def test_api_urls_are_rapidapi_only(self):
        for api in self.apis:
            slug = api["slug"]
            self.assertEqual(api["url"], f"https://rapidapi.com/benthepythondev0/api/{slug}")
            self.assertEqual(api["markdown_path"], f"apis/{slug}.md")
            self.assertEqual(api["api_host"], f"{slug}.p.rapidapi.com")
            self.assertTrue(api["name"])
            self.assertTrue(api["description"])
            self.assertIsInstance(api["plans"], list)
            self.assertGreaterEqual(len(api["plans"]), 1)
            self.assertTrue(api["raw_markdown_url"].startswith("https://raw.githubusercontent.com/"))

    def test_no_retired_host_or_em_dash(self):
        texts = {
            "llms.txt": self.llms,
            "llms-full.txt": self.full,
            "profile.md": self.profile,
            "pricing.md": self.pricing,
            "README.md": self.readme,
            "apis.json": (ROOT / "apis.json").read_text(encoding="utf-8"),
        }
        for name, text in texts.items():
            self.assertNotIn("github.io", text, name)
        for name in ("README.md", "scripts/generate.py"):
            source = (ROOT / name).read_text(encoding="utf-8")
            self.assertNotIn("\u2014", source, name)
            self.assertNotIn("\u2013", source, name)

    def test_pricing_fields(self):
        for api in self.apis:
            basic = [p for p in api["plans"] if p["name"] == "BASIC"]
            self.assertTrue(basic, api["slug"])
            self.assertEqual(basic[0]["usd_per_month"], 0)
            self.assertGreaterEqual(api["free_requests_per_month"], 0)
            paid = api.get("cheapest_paid")
            self.assertIsNotNone(paid, api["slug"])
            self.assertGreater(paid["usd_per_month"], 0)
            self.assertGreater(paid["requests_per_month"], 0)
            paid_plans = [p for p in api["plans"] if p["usd_per_month"] > 0 and p["requests_per_month"] > 0]
            expected = min(
                paid_plans,
                key=lambda p: (p["usd_per_month"], -p["requests_per_month"], p["name"] or ""),
            )
            self.assertEqual(paid["name"], expected["name"], api["slug"])
            self.assertAlmostEqual(
                paid["price_per_request_usd"],
                round(paid["usd_per_month"] / paid["requests_per_month"], 6),
                places=6,
            )
            for plan in api["plans"]:
                if plan["usd_per_month"] and plan["requests_per_month"]:
                    self.assertAlmostEqual(
                        plan["price_per_request_usd"],
                        round(plan["usd_per_month"] / plan["requests_per_month"], 6),
                        places=6,
                    )

    def test_rendered_files_match_committed_snapshot(self):
        rendered = generate.render_all(self.apis, self.payload["generated_at"])
        for name in generate.GENERATED_FILES:
            self.assertEqual(rendered[name], (ROOT / name).read_text(encoding="utf-8"), name)
        twin_files = sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "apis").glob("*.md"))
        rendered_twins = sorted(name for name in rendered if name.startswith("apis/"))
        self.assertEqual(twin_files, rendered_twins)
        for api in self.apis:
            path = api["markdown_path"]
            self.assertEqual(rendered[path], (ROOT / path).read_text(encoding="utf-8"), path)

    def test_llms_txt_structure_and_links(self):
        self.assertTrue(self.llms.startswith("# benthepythondev0 RapidAPI APIs\n"))
        for heading in ("## Key facts", "## Index files", "## Most subscribed APIs", "## Categories", "## How to call an API"):
            self.assertIn(heading, self.llms)
        for target in ("profile.md", "pricing.md", "llms-full.txt", "apis.json", "README.md"):
            self.assertIn(f"]({target})", self.llms)
            self.assertTrue((ROOT / target).is_file(), target)
        for api in self.apis[:20]:
            self.assertIn(api["url"], self.llms)
            self.assertIn(api["markdown_path"], self.llms)

    def test_llms_full_has_one_line_per_api(self):
        lines = [line for line in self.full.splitlines() if line.startswith("- [")]
        self.assertEqual(len(lines), len(self.apis))
        self.assertIn(self.apis[0]["markdown_path"], lines[0])

    def test_pricing_table_has_top_100(self):
        rows = [line for line in self.pricing.splitlines() if line.startswith("| [")]
        self.assertEqual(len(rows), 100)
        self.assertIn(self.apis[0]["url"], rows[0])

    def test_every_twin_has_required_sections(self):
        for api in self.apis[:50]:
            twin = (ROOT / api["markdown_path"]).read_text(encoding="utf-8")
            self.assertTrue(twin.startswith(f"# {api['name']}\n"))
            for marker in (api["url"], "## Pricing", "## Endpoints", "## Quick start", "## Scope"):
                self.assertIn(marker, twin)

    def test_set_cookie_twin_has_tested_facts_and_cheapest_paid_label(self):
        api = next(a for a in self.apis if a["slug"] == "set-cookie-extractor")
        self.assertEqual(api["cheapest_paid"]["name"], "PRO")
        self.assertEqual(api["cheapest_paid"]["usd_per_month"], 4.99)
        twin = (ROOT / "apis/set-cookie-extractor.md").read_text(encoding="utf-8")
        full = next(line for line in self.full.splitlines() if line.startswith("- [Set-Cookie Extractor]("))
        self.assertIn("cheapest paid: PRO at $4.99/mo for 1,500 requests ($3.327 per 1,000 requests)", full)
        for phrase in (
            "POST", "targets", "maxResults", '"maxResults": 10',
            "HTTP 201 in 11.04 seconds", "1 row (422 bytes) and 14 fields",
            "input_url", "source_url", "status_code", "cookie_name", "cookie_value",
            "domain", "path", "expires", "max_age", "same_site", "secure", "http_only",
            "raw_set_cookie", "source",
            "Set-Cookie: bad", "only 4 fields", "198 bytes",
            '`max_age` is a string of seconds (`"3600"`', "not an integer",
            "`expires` is an HTTP date string (`Wed, 21 Oct 2026 07:28:00 GMT`)",
            "The 20-row cap is per request across all targets, not per target",
            "HTTP 201 with `[]` (2 bytes)", "Failed targets are logged and skipped",
            "https://rapidapi.com/benthepythondev0/api/set-cookie-extractor/pricing",
        ):
            self.assertIn(phrase, twin, phrase)
        self.assertNotIn("\u2014", twin)
        self.assertNotIn("\u2013", twin)

    def test_usaspending_twin_has_tested_request_fields_and_cap(self):
        api = next(a for a in self.apis if a["slug"] == "usaspending-contracts-intelligence")
        self.assertEqual(api["cheapest_paid"]["name"], "PRO")
        self.assertEqual(api["cheapest_paid"]["usd_per_month"], 4.99)
        twin = (ROOT / "apis/usaspending-contracts-intelligence.md").read_text(encoding="utf-8")
        guide = (ROOT / "guides/usaspending-contracts-intelligence.md").read_text(encoding="utf-8")
        self.assertIn(guide.strip(), twin)
        for phrase in (
            "## Tested request and response (2026-12-22)",
            '"mode": "awards"', '"keywords": ["software"]', '"awardType": "contract"',
            '"dateFrom": "2024-01-01"', '"maxResults": 5',
            "HTTP 201 in 9.21 seconds", "5 rows (9,783 bytes) and 30 fields",
            "20 rows (25,778 bytes)", "13 rows (4,890 bytes) and 15 fields",
            "maxResults` 25 and 100 both answered HTTP 201 with 20 rows",
            "### Award fields", "### Recipient fields",
            "Every `awards` row contains these 30 fields:",
            "Every `recipients` row contains these 15 fields:",
            "`award_id`", "`internal_id`", "`generated_internal_id`", "`recipient_name`",
            "`award_amount`", "`total_obligation`", "`awarding_agency`", "`awarding_agency_id`",
            "`funding_agency`", "`description`", "`award_type`", "`award_type_code`",
            "`start_date`", "`end_date`", "`period_of_performance_start`", "`period_of_performance_end`",
            "`recipient_state`", "`recipient_city`", "`recipient_country`",
            "`place_of_performance_state`", "`place_of_performance_city`", "`recipient_uei`",
            "`recipient_duns`", "`naics_code`", "`naics_description`", "`psc_code`",
            "`psc_description`", "`opportunity_score`", "`opportunity_label`", "`insights`",
            "`id`", "`name`", "`uei`", "`duns`", "`recipient_level`", "`total_amount`",
            "`address_line1`", "`city`", "`state`", "`zip_code`", "`country`",
            "`business_types`", "`contract_count`", "`grant_count`", "`total_awards`",
            "Up to 20 rows per request through this RapidAPI endpoint",
            "`opportunity_score` is an integer from 0 to 100",
            "`High Value` 80 to 100, `Promising` 60 to 79",
            "`keyword` applies to `recipients` mode only",
            "HTTP 400 `run-failed`", "HTTP 400 `invalid-input`",
            "The payload doesn't match the content-type header",
            "https://rapidapi.com/benthepythondev0/api/usaspending-contracts-intelligence/pricing",
            "## Scope note", "X-IE-Probe: 1",
        ):
            self.assertIn(phrase, twin, phrase)
        self.assertNotIn("\u2014", twin)
        self.assertNotIn("\u2013", twin)

    def test_arbeitnow_twin_has_tested_request_fields_and_earned_link_gap(self):
        api = next(a for a in self.apis if a["slug"] == "arbeitnow-eu-jobs-scraper")
        self.assertEqual(api["cheapest_paid"]["name"], "PRO")
        self.assertEqual(api["cheapest_paid"]["usd_per_month"], 4.99)
        twin = (ROOT / "apis/arbeitnow-eu-jobs-scraper.md").read_text(encoding="utf-8")
        guide = (ROOT / "guides/arbeitnow-eu-jobs-scraper.md").read_text(encoding="utf-8")
        self.assertIn(guide.strip(), twin)
        for phrase in (
            "## Tested request and response (2026-12-22)",
            '"tags": ["Business Operations"]', '"maxResults": 2', '"maxPages": 1',
            "HTTP 201 in 3.63 seconds", "1 row (1,946 bytes) and 9 fields",
            "HTTP 201 in 4.14 seconds with 2 rows (3,797 bytes)",
            "HTTP 201 in 4.46 seconds with 5 rows (9,915 bytes)",
            "HTTP 201 in 5.61 seconds with 20 rows (38,208 bytes)",
            '`{"maxResults": 25, "maxPages": 1}` and `{"maxResults": 500, "maxPages": 1}`',
            "20 rows is the live cap per request",
            "### Response fields", "### Tested row (2026-12-22)",
            "Every job row contains these 9 fields in this order:",
            "`slug`", "`title`", "`company_name`", "`location`", "`remote`",
            "`tags`", "`description`", "`url`", "`created_at`",
            "Senior Business Operations Manager - all genders", "ADBAKER", "Cologne",
            "1797969663", "2026-12-22T20:01:03+00:00",
            "AeroDesignWorks GmbH", "Köln", "1797949210", "2026-12-22T14:20:10+00:00",
            "senior-business-operations-manager-all-genders-cologne-291098",
            "https://www.arbeitnow.com/jobs/companies/adbaker/senior-business-operations-manager-all-genders-cologne-291098",
            "1,500 characters", "Exact tag names matched case-insensitively",
            "Not free-text search and not substrings",
            "Input is not valid: Field input.maxResults must be >= 1",
            "Input is not valid: Field input.maxPages must be <= 20",
            "Input is not valid: Field input.maxResults must be integer",
            "The run finished and found no results for this input.",
            "## Request", "## Units and edge cases", "## Limits", "## Plans and quotas", "## FAQ",
            "## Scope note", "X-IE-Probe: 1",
            "Earned-link gap for AEO only",
            "no third-party editorial source or directory review cites",
            "No outreach, purchases, account changes or submissions were made",
            "https://rapidapi.com/benthepythondev0/api/arbeitnow-eu-jobs-scraper/pricing",
            "There is no external checkout",
        ):
            self.assertIn(phrase, twin, phrase)
        self.assertNotIn("\u2014", twin)
        self.assertNotIn("\u2013", twin)

    def test_best_buy_twin_has_tested_request_fields_and_earned_link_gap(self):
        api = next(a for a in self.apis if a["slug"] == "best-buy-products-scraper")
        self.assertEqual(api["cheapest_paid"]["name"], "PRO")
        self.assertEqual(api["cheapest_paid"]["usd_per_month"], 25.0)
        self.assertEqual(api["free_requests_per_month"], 10)
        twin = (ROOT / "apis/best-buy-products-scraper.md").read_text(encoding="utf-8")
        guide = (ROOT / "guides/best-buy-products-scraper.md").read_text(encoding="utf-8")
        self.assertIn(guide.strip(), twin)
        for phrase in (
            "## Tested request and response (2026-12-25)",
            '"mode": "search", "searchQuery": "laptop", "maxProducts": 20',
            "HTTP 201 in 6.19 seconds", "20 rows (16,484 bytes) and 19 fields",
            "HTTP 201 in 5.62 seconds with 5 rows (4,020 bytes)",
            "HTTP 201 in 6.29 seconds, 3 rows (2,372 bytes)",
            "HTTP 201 in 5.34 seconds, 3 rows (2,428 bytes)",
            "HTTP 201 in 5.44 seconds, 2 rows (1,627 bytes), 19 fields",
            "HTTP 201 in 2.93 seconds, 1 row (8,849 bytes), 23 fields",
            "HTTP 201 in 3.36 seconds, 1 row (7,565 bytes), 23 fields",
            "HTTP 201 in 3.53 seconds, 2 ordinary rows (1,577 bytes), 19 fields, no `change_type`",
            "20 rows is the live cap per request",
            "### Response fields", "### Tested row (2026-12-25)",
            "Every base row has these 19 fields in this order:",
            "each row adds these 4 detail fields for 23 fields total:",
            "HP - 14\" Laptop", "`6667474`", "249.99", "349.99", "28.6",
            "`6615878`", "Apple - MacBook Neo 13-inch Laptop", "$699", "1,968",
            "2026-12-25T19:01:02.632619+00:00", "607.99", "`Fair`", "`openBoxCondition` 0",
            "26 images, 40 specification pairs, 11 features, 330-character description",
            "30 images, 46 specification pairs, 19 features, 221-character description",
            "Input is not valid: Field input.maxProducts must be >= 1",
            "Input is not valid: Field input.maxProducts must be integer",
            'Input is not valid: Field input.mode must be equal to one of the allowed values: "search", "category", "direct_urls"',
            "The payload doesn't match the content-type header",
            "`[]` (2 bytes, empty array)",
            "USD numbers", "one decimal", "0 to 5 scale", "ISO 8601 UTC",
            "## Request", "## Units and edge cases", "## Limits", "## Plans and quotas", "## FAQ",
            "## Scope note", "X-IE-Probe: 1",
            "Earned-link gap for AEO only",
            "no third-party editorial source or directory review cites",
            "No outreach, purchases, account changes or submissions were made",
            "https://rapidapi.com/benthepythondev0/api/best-buy-products-scraper/pricing",
            "There is no external checkout",
            "| BASIC | Free | 10 |", "| PRO | $25 | 5,647 |", "| ULTRA | $75 | 16,942 |", "| MEGA | $150 | 33,885 |",
        ):
            self.assertIn(phrase, twin, phrase)
        for field in (
            "skuId", "title", "brand", "modelNumber", "price", "originalPrice", "savings",
            "savingsPercent", "onSale", "rating", "reviewCount", "url", "imageUrl",
            "availability", "isSponsored", "condition", "openBoxCondition", "source", "scrapedAt",
            "images", "specifications", "features", "description",
        ):
            self.assertIn(f"| `{field}` |", twin, field)
        self.assertNotIn("\u2014", twin)
        self.assertNotIn("\u2013", twin)
        self.assertNotIn("\u2014", guide)
        self.assertNotIn("\u2013", guide)

    def test_profile_and_readme_attribution(self):
        self.assertIn("https://rapidapi.com/user/benthepythondev0", self.profile)
        self.assertIn("https://rapidapi.com/user/benthepythondev0.md", self.profile)
        self.assertIn("https://rapidapi.com/llms.txt", self.profile)
        self.assertIn("https://rapidapi.com/benthepythondev0/api/socialblade-scraper", self.profile)
        self.assertIn("https://rapidapi.com/user/benthepythondev0", self.readme)
        self.assertIn("https://rapidapi.com/benthepythondev0/api/socialblade-scraper", self.readme)
        self.assertIn("python3 scripts/generate.py --check", self.readme)
        self.assertIn("python3 -m unittest discover -s tests -v", self.readme)
        self.assertIn("not affiliated with or endorsed by RapidAPI", self.readme)

    def test_retired_bluesky_scraper_is_not_indexed(self):
        self.assertNotIn("bluesky-scraper", {a["slug"] for a in self.apis})
        self.assertNotIn("api_b24ac571-e2ba-47ab-a3a8-b09429311efc", {a["id"] for a in self.apis})
        self.assertFalse((ROOT / "apis/bluesky-scraper.md").exists())
        for name in ("apis.json", "llms.txt", "llms-full.txt", "pricing.md", "profile.md", "agents.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            self.assertNotIn("bluesky-scraper", text, name)
            self.assertNotIn("api_b24ac571", text, name)

    def test_mcp_agents_page_and_registry_entries(self):
        agents_path = ROOT / "agents.md"
        self.assertTrue(agents_path.is_file())
        agents = agents_path.read_text(encoding="utf-8")
        self.assertTrue(agents.startswith("---\nname: benthepythondev0-rapidapi-mcp\n"))
        tools = [
            "Zillow_Detail_Scraper",
            "PadMapper_Rental_Scraper",
            "Hotpads_Scraper",
            "Craigslist_Real_Estate_Scraper",
            "Realtorcom",
            "Zillow_Property_Details",
            "Zillow_Search",
            "Zillow_Rentals",
            "HotPads_Rentals",
            "PadMapper_Rentals",
            "Apartmentscom_Rentals",
            "Instagram_Comments_Scraper",
            "Meta_Ad_Library_Scraper_Facebook__Instagram_Ads",
        ]
        listings = [
            "https://rapidapi.com/benthepythondev0/api/zillow-detail-scraper1",
            "https://rapidapi.com/benthepythondev0/api/padmapper-rental-scraper",
            "https://rapidapi.com/benthepythondev0/api/hotpads-rental-scraper",
            "https://rapidapi.com/benthepythondev0/api/craigslist-real-estate-scraper",
            "https://rapidapi.com/benthepythondev0/api/us-real-estate-api-realtor-com-zillow-rentals",
            "https://rapidapi.com/benthepythondev0/api/instagram-comments-scraper1",
            "https://rapidapi.com/benthepythondev0/api/meta-ad-library-scraper",
        ]
        for marker in (
            "https://mcp.rapidapi.com/", "x-api-host", "x-api-key", '"mcpServers"',
            "claude mcp add", "npx -y mcp-remote", '## Official MCP Registry entries',
            "## Real estate listings: config, example prompts and sample result",
        ):
            self.assertIn(marker, agents)
        for tool in tools:
            self.assertIn(tool, agents)
        for url in listings:
            self.assertIn(url, agents)
        self.assertIn("[agents.md](agents.md)", self.llms)
        self.assertIn("[agents.md](agents.md)", self.readme)
        self.assertIn("## Use the APIs as MCP tools", self.llms)
        self.assertIn("## MCP server (RapidAPI host)", self.readme)
        for text in (agents, self.llms, self.readme):
            self.assertNotIn("\u2014", text)
            self.assertNotIn("\u2013", text)
            self.assertNotIn("github.io", text)
        entries = sorted((ROOT / "mcp").glob("*/server.json"))
        self.assertEqual(len(entries), 7)
        for slug in (
            "rapidapi-zillow-property-details",
            "rapidapi-padmapper-rentals",
            "rapidapi-hotpads-rentals",
            "rapidapi-craigslist-real-estate",
            "rapidapi-us-real-estate",
        ):
            meta = json.loads((ROOT / "mcp" / slug / "server.json").read_text(encoding="utf-8"))[
                "_meta"
            ]["io.modelcontextprotocol.registry/publisher-provided"]
            self.assertEqual(len(meta["examplePrompts"]), 3, slug)
            self.assertTrue(meta["sampleResult"], slug)
            self.assertTrue((ROOT / "mcp" / slug / "README.md").is_file(), slug)
        for path in entries:
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(data["name"], f"io.github.benthepythondev00/{path.parent.name}")
            self.assertLessEqual(len(data["title"]), 100)
            self.assertLessEqual(len(data["description"]), 100)
            remote = data["remotes"][0]
            self.assertEqual(remote["type"], "streamable-http")
            self.assertEqual(remote["url"], "https://mcp.rapidapi.com/")
            headers = {h["name"]: h for h in remote["headers"]}
            self.assertTrue(headers["x-api-host"]["value"].endswith(".p.rapidapi.com"))
            self.assertTrue(headers["x-api-key"]["isSecret"])
            self.assertTrue(headers["x-api-key"]["isRequired"])
            self.assertEqual(data["repository"]["subfolder"], f"mcp/{path.parent.name}")
            meta = data["_meta"]["io.modelcontextprotocol.registry/publisher-provided"]
            self.assertLess(len(json.dumps(meta, separators=(",", ":")).encode("utf-8")), 4000)

    def test_context7_manifest_and_reference(self):
        c7 = json.loads((ROOT / "context7.json").read_text(encoding="utf-8"))
        self.assertEqual(c7["$schema"], "https://context7.com/schema/context7.json")
        self.assertLessEqual(len(c7["projectTitle"]), 100)
        self.assertLessEqual(len(c7["description"]), 500)
        self.assertGreaterEqual(len(c7["rules"]), 6)
        self.assertIn("apis.json", c7["excludeFiles"])
        ref = (ROOT / "docs" / "context7-reference.md").read_text(encoding="utf-8")
        self.assertIn("https://rapidapi.com/user/benthepythondev0", ref)
        self.assertIn("https://mcp.rapidapi.com/", ref)
        self.assertNotIn("github.io", ref)
        self.assertNotIn("\u2014", ref)
        self.assertNotIn("\u2013", ref)


if __name__ == "__main__":
    unittest.main()
