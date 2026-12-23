#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
for dir in clocks ruler league dynamics market
do
    timeout 120 python3 -B -I "$dir/check.py" > "$tmp"
    diff -u "$dir/report.txt" "$tmp"
    printf '%s passed\n' "$dir"
done
