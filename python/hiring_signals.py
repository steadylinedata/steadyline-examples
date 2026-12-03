"""Which of my target accounts are hiring fast, and for what? (Workday, Greenhouse, Lever, Ashby)

pip install "apify-client>=2" ; export APIFY_TOKEN=...
python hiring_signals.py figma.com ramp.com notion.so
"""
import os, sys
from apify_client import ApifyClient

accounts = sys.argv[1:] or ["figma.com", "ramp.com", "notion.so"]
client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("steadyline/ats-jobs-feed").call(run_input={"mode": "companySummary", "companies": accounts})
rows = list(client.dataset(run.default_dataset_id).iterate_items())
for r in sorted((r for r in rows if r.get("status") == "ok"), key=lambda r: -(r.get("newRoles30d") or 0)):
    print(f'{r["company"]:<20} open={r["openRoles"]:<5} new7d={r["newRoles7d"]:<4} new30d={r["newRoles30d"]:<5} top={r["topFunction"]:<12} {r["hiringSignal"]}')
for r in rows:
    if r.get("status") != "ok":
        print(f'{r["input"]}: {r.get("status")} (not charged)')
