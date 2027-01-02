#!/bin/sh
set -eu
cd "$(dirname "$0")"
case "${1-}" in ''|full) ;; *) echo 'Use sh verify.sh [full]' >&2; exit 2 ;; esac
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
compare() {
    (cd "$1" && timeout 120 python3 -B -I "$2" > "$d/check" && diff -u "$3" "$d/check")
    printf 'Matched %s/%s\n' "$1" "$3"
}
compare clockscan witness.py witness.txt
compare signal certificate.py certificate.txt
compare lower check_lower.py lower.txt
compare lower ruler420.py ruler420.txt
compare rulerscan insertion.py insertion.txt
if [ "${1-}" != full ]; then exit 0; fi
timeout 120 g++ -std=c++17 -O3 clockscan/scan.cpp -o "$d/scan"
for group in small 44 45 46; do timeout 120 "$d/scan" "$group"; done > "$d/scan.txt"
diff -u clockscan/scan.txt "$d/scan.txt"
echo 'Matched clockscan/scan.txt'
for f in spans layers; do
    timeout 120 g++ -std=c++17 -O3 -march=native "rulerscan/$f.cpp" -o "$d/$f"
    for n in 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18
    do timeout 120 "$d/$f" "$n" "$n"; done > "$d/$f.txt"
    diff -u rulerscan/spans.txt "$d/$f.txt"
    echo "Matched rulerscan/spans.txt using $f"
done
