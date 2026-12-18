#!/usr/bin/env bash
# Build the site with production settings and publish it.
#
# What it does:
#   1. pelican builds content/ -> output/ using publishconf.py (absolute URLs, feeds)
#   2. aws s3 sync makes the bucket match output/ exactly (--delete prunes removed pages)
#   3. a CloudFront invalidation drops the CDN's cached copies so changes are visible now
set -euo pipefail
cd "$(dirname "$0")"

BUCKET=zacharyparmley.com

uv run pelican content -o output -s publishconf.py

aws s3 sync output/ "s3://$BUCKET" --delete

DISTRIBUTION_ID=$(aws cloudfront list-distributions \
  --query "DistributionList.Items[?contains(Aliases.Items || \`[]\`, '$BUCKET')].Id | [0]" \
  --output text)
aws cloudfront create-invalidation --distribution-id "$DISTRIBUTION_ID" --paths "/*" >/dev/null

echo "Deployed https://$BUCKET (CloudFront $DISTRIBUTION_ID, cache invalidated)"
