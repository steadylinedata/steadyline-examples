"""Fetch pages as token-lean Markdown for an LLM prompt, with exact token savings.

pip install "apify-client>=2" ; export APIFY_TOKEN=...
python page_to_markdown.py https://stripe.com/pricing
"""
import os, sys
from apify_client import ApifyClient

urls = sys.argv[1:] or ["https://docs.python.org/3/tutorial/classes.html"]
client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("steadyline/web-page-to-llm-context").call(run_input={"startUrls": [{"url": u} for u in urls], "mode": "lean"})
for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("url"), {k: v for k, v in item.items() if "oken" in k})
    print((item.get("markdown") or "")[:400], "\n---")
