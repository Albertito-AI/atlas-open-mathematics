#!/bin/sh
# From a checkout of the review branch, run sh replay.sh in this directory.
set -eu
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
reference=${1:-"$here/../dec15"}
reference=$(CDPATH='' cd -- "$reference" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
python3 -B -I "$here/burnside.py"
python3 -B -I "$here/powers.py"
g++ -O3 -std=c++17 -Wall -Wextra -fopenmp "$here/ordered.cpp" -o ordered
export OMP_NUM_THREADS="${OMP_NUM_THREADS:-2}"
./ordered
python3 -B -I "$here/compare.py" "$reference"
