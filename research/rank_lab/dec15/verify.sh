#!/bin/sh
# Full deterministic rank checks. The numerical motion study is separate.
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
export LC_ALL=C
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
python3 certificates.py > "$out/exact"
diff -u certificates.txt "$out/exact"
cat "$out/exact"
python3 seventeen.py > "$out/steps"
diff -u seventeen.txt "$out/steps"
sh rank15/verify.sh
(
  cd balanced
  g++ -O3 -std=c++17 balanced.cpp -o "$out/balanced"
  "$out/balanced" > "$out/balanced.txt"
  diff -u balanced.txt "$out/balanced.txt"
  python3 check_balanced.py
)
(
  cd sixsplit
  g++ -O3 -std=c++17 six.cpp -o "$out/six"
  "$out/six" > "$out/six.txt"
  diff -u result.txt "$out/six.txt"
  python3 verify_six.py
)
(
  cd sixteen7
  g++ -O3 -std=c++17 -fopenmp seven.cpp -o "$out/seven"
  "$out/seven" --list > "$out/list"
  grep -v '^P ' "$out/list" > "$out/seven.txt"
  diff -u summary.txt "$out/seven.txt"
  python3 verify_seven.py < "$out/list"
)
(
  cd sixteen664
  g++ -O3 -std=c++17 split664.cpp -o "$out/split664"
  "$out/split664" > "$out/split664.txt"
  diff -u split664.txt "$out/split664.txt"
  tail -n 2 "$out/split664.txt"
)
(
  cd sixteen655
  g++ -O3 -std=c++17 -fopenmp sixteen655.cpp -o "$out/check655"
  "$out/check655" > "$out/655.txt"
  diff -u sixteen655.txt "$out/655.txt"
  tail -n 2 "$out/655.txt"
)
echo 'All exact enumeration and determinant checks reproduced the supplied results.'
