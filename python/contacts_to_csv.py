"""Company domains -> one CRM-ready row per company (best contact, phone, socials) -> contacts.csv

pip install "apify-client>=2"
export APIFY_TOKEN=...   # free Apify account is enough
python contacts_to_csv.py zendesk.com klaviyo.com semrush.com
"""
import csv, os, sys
from apify_client import ApifyClient

domains = sys.argv[1:] or ["zendesk.com", "klaviyo.com", "semrush.com"]
client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("steadyline/website-contact-extractor").call(
    run_input={"startUrls": domains, "maxPagesPerSite": 4},
)
cols = ["site", "companyName", "bestContact", "bestContactType", "bestContactSource", "primaryPhone", "linkedin", "twitter", "contactPage"]
with open("contacts.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    for item in client.dataset(run.default_dataset_id).iterate_items():
        w.writerow(item)
print("wrote contacts.csv")
