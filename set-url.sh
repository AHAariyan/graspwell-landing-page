#!/bin/sh
# Change the site's public address everywhere in one go.
# The current address is kept in the file SITE_URL (the ONE place). Usage:
#   ./set-url.sh https://your-final-address/
set -eu
cd "$(dirname "$0")"
[ $# -eq 1 ] || { echo "usage: ./set-url.sh https://your-final-address/"; exit 1; }
OLD=$(cat SITE_URL)
NEW=$1
case "$NEW" in https://*/) ;; *) echo "The address must start with https:// and end with /"; exit 1;; esac
for f in index.html privacy.html robots.txt sitemap.xml; do
  OLD="$OLD" NEW="$NEW" perl -pi -e 's/\Q$ENV{OLD}\E/$ENV{NEW}/g' "$f"
done
printf '%s\n' "$NEW" > SITE_URL
echo "Site address changed: $OLD -> $NEW"
grep -c "$NEW" index.html privacy.html robots.txt sitemap.xml
