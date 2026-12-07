# Steadyline Data examples

Copy-paste examples for the [Steadyline Data](https://steadylinedata.com) pay-per-result web-data tools on Apify. A free Apify account is enough to run them (new accounts include monthly free platform credit). Set `APIFY_TOKEN` and run.

| Example | What it does | Tool |
|---|---|---|
| [`python/contacts_to_csv.py`](python/contacts_to_csv.py) | Domains in, CRM-ready CSV out: best public contact, phone, socials | [Website Contact Scraper](https://apify.com/steadyline/website-contact-extractor) |
| [`python/hiring_signals.py`](python/hiring_signals.py) | Which target accounts are hiring fast and in which function (Workday, Greenhouse, Lever, Ashby) | [Jobs + Hiring Signals](https://apify.com/steadyline/ats-jobs-feed) |
| [`python/page_to_markdown.py`](python/page_to_markdown.py) | Web pages as token-lean Markdown, with exact token savings | [Web Page to LLM Context](https://apify.com/steadyline/web-page-to-llm-context) |
| [`python/merge_and_dedupe.py`](python/merge_and_dedupe.py) | Merge scraper datasets, remove exact and fuzzy duplicates, write a clean CSV | [Dataset Merge & Fuzzy Dedupe](https://apify.com/steadyline/dataset-merge-dedupe) |
| [`curl/run_sync.sh`](curl/run_sync.sh) | One synchronous HTTP call, JSON back | any Actor |
| [`n8n/domains-to-best-contact.json`](n8n/domains-to-best-contact.json) | Importable n8n workflow using the HTTP Request node | [Website Contact Scraper](https://apify.com/steadyline/website-contact-extractor) |
| [`langchain/agent_tool.py`](langchain/agent_tool.py) | LangGraph agent with two Steadyline tools | contacts + jobs |

Other tools in the same family: [Team Page Scraper](https://apify.com/steadyline/website-team-extractor), [Bulk HTTP Request Runner](https://apify.com/steadyline/http-request-runner), [Shopify Store Profiler](https://apify.com/steadyline/shopify-store-profiler). All 21: https://steadylinedata.com

## Make and Zapier

Both can call any Actor through Apify's official apps ("Run Actor" action), or through a plain HTTP module with the same URL as [`curl/run_sync.sh`](curl/run_sync.sh). Use the Actor id (for example `steadyline/website-contact-extractor`) and the JSON input shown on its Store page.

## MCP

Every tool is also available to AI agents over MCP: see [web-data-tools](https://github.com/steadylinedata/web-data-tools).

## Notes

Tools read public pages only and respect robots.txt. Results are as published on the site at run time. Prices are per result and shown on each Store page.

MIT licensed. Issues and requests welcome.
