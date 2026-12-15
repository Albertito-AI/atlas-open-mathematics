#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
export LC_ALL=C
python3 slice.py > "$out/slice.txt"
diff -u slice.txt "$out/slice.txt"
cat "$out/slice.txt"
g++ -std=c++17 -O3 cover.cpp -o "$out/cover"
"$out/cover" > "$out/cover.txt"
diff -u cover.txt "$out/cover.txt"
cat "$out/cover.txt"
g++ -std=c++17 -O3 independent.cpp -o "$out/independent"
"$out/independent" > "$out/independent.log"
diff -u independent.log "$out/independent.log"
tail -n 2 "$out/independent.log"
python3 witnesses.py > "$out/witnesses.txt"
diff -u witnesses.txt "$out/witnesses.txt"
cat "$out/witnesses.txt"
python3 upper.py > "$out/upper.txt"
diff -u upper.txt "$out/upper.txt"
cat "$out/upper.txt"
echo 'All five checks reproduced the recorded outputs.'
