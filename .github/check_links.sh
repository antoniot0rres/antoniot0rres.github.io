#!/usr/bin/env bash
# Check the files named in CONFIG (index.html) and every link, including links.json.
# Run from the repository root.
set -eo pipefail

files=$(grep -oE '\b(image|depth|icon): *"[^"]+"' index.html | cut -d'"' -f2 || true)
urls=$(grep -oE '\burl: *"https?://[^"]+"' index.html | cut -d'"' -f2 || true)
if [ -z "$files" ] || [ -z "$urls" ]; then
  echo "::error::Found no files or no links in index.html"
  exit 1
fi
listed=$(jq -er '(.links + .social)[].url' links.json)
urls=$(printf '%s\n' "$urls" "$listed")

failed=0
while read -r file; do
  if [ -f "$file" ]; then
    echo "ok $file"
  else
    echo "::error::Missing file: $file"
    failed=1
  fi
done <<< "$files"

while read -r url; do
  code=$(curl -sSL -o /dev/null -w '%{http_code}' --max-time 20 --retry 2 "$url" || true)
  case "$code $url" in
    2??" "*) echo "ok $code $url" ;;
    404" "* | 410" "*) echo "::error::Broken link ($code): $url"; failed=1 ;;
    *linkedin.com/* | *instagram.com/*) echo "::warning::Not verifiable ($code): $url" ;;
    *) echo "::error::Link check failed ($code): $url"; failed=1 ;;
  esac
done <<< "$urls"

exit "$failed"
