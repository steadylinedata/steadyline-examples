#!/usr/bin/env bash
# One call, results back as JSON. Needs APIFY_TOKEN (free Apify account).
curl -s -X POST "https://api.apify.com/v2/acts/steadyline~website-contact-extractor/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"startUrls":["zendesk.com","klaviyo.com"],"maxPagesPerSite":3}' | python3 -m json.tool | head -60
