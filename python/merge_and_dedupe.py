"""Merge scraper datasets, remove exact + fuzzy duplicates, write leads.csv

pip install "apify-client>=2"
export APIFY_TOKEN=...   # free Apify account is enough
python merge_and_dedupe.py <datasetId> [<datasetId> ...]    # no ids: demo with inline rows
"""
import csv, os, sys
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
ids = sys.argv[1:]
demo = [
    {"company": "Acme Corporation", "email": "jane@acme.com", "phone": "", "website": "https://www.acme.com/?utm_source=x"},
    {"company": "ACME Corp.", "email": "Jane@ACME.com", "phone": "415-555-0134", "website": "http://acme.com"},
    {"company": "Umbrella Corp", "email": "", "phone": "", "website": "umbrella.example"},
    {"company": "Umbrela Corporation", "email": "", "phone": "212-555-0101", "website": ""},
    {"company": "Globex GmbH", "email": "h@globex.de", "phone": "", "website": "globex.de"},
]
run_input = {
    "dedupeFields": ["email"],        # same email = same person
    "fuzzyFields": ["company"],       # similar company name = same company
    "similarityThreshold": 90,
    "keep": "merge",                  # keep one row, fill its empty fields from the duplicates
}
run_input.update({"datasetIds": ids} if ids else {"items": demo})
run = client.actor("steadyline/dataset-merge-dedupe").call(run_input=run_input)
rows = list(client.dataset(run.default_dataset_id).iterate_items())
cols = sorted({k for r in rows for k in r})
with open("leads.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
summary = client.key_value_store(run.default_key_value_store_id).get_record("SUMMARY")["value"]
print(f'{summary["itemsRead"]} in, {summary["uniqueRecords"]} unique, {summary["duplicatesFound"]} duplicates -> leads.csv')
