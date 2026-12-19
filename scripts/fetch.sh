#!/bin/sh
# Refresh the archive from a new WGMS Fluctuations of Glaciers (FoG) release. The download URL changes with each
# release (see https://wgms.ch/data_databaseversions/); pass it as the first argument.
#   scripts/fetch.sh https://wgms.ch/downloads/DOI-WGMS-FoG-2026-02-10.zip
set -eu
cd "$(dirname "$0")/../archive"
tmp=$(mktemp -d)
curl -fsSL -A "datahub.io data bot" -o "$tmp/fog.zip" "$1"
unzip -o -q -j "$tmp/fog.zip" data/mass_balance.csv -d "$tmp" && mv "$tmp/mass_balance.csv" fog-mass-balance.csv
unzip -o -q -j "$tmp/fog.zip" data/glacier.csv -d "$tmp"
python3 - "$tmp/glacier.csv" <<'PY'
import csv, sys
mb = {r["glacier_id"] for r in csv.DictReader(open("fog-mass-balance.csv", encoding="utf-8")) if r["annual_balance"].strip()}
cols = ["country", "short_name", "names", "id", "latitude", "longitude", "gtng_region"]
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8")) if r["id"] in mb]
w = csv.DictWriter(open("fog-glacier.csv", "w", newline="", encoding="utf-8"), fieldnames=cols, extrasaction="ignore", lineterminator="\n")
w.writeheader(); w.writerows(rows)
PY
curl -fsSL -A "datahub.io data bot" -o wgms-reference-glaciers.html https://wgms.ch/products_ref_glaciers/
rm -rf "$tmp"
