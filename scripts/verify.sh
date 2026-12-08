#!/bin/sh
# Verify the Tier 1 locked-template calculators.
# Runs each calculator and diffs its output against the verified
# Step 0 output saved in examples/. Exits non-zero on any
# difference. No data is invented here; the examples/ files are
# the single source of truth.
# Usage: sh scripts/verify.sh   (or: ./scripts/verify.sh)
set -u
cd "$(dirname "$0")/.."

fail=0
check() {
  # $1 = calculator file, $2 = expected output file
  tmp="$(mktemp)"
  if ! python3 "$1" > "$tmp" 2>&1; then
    echo "FAIL: $1 did not run"
    fail=1
    rm -f "$tmp"
    return
  fi
  if diff -q "$tmp" "$2" >/dev/null 2>&1; then
    echo "PASS: $1 matches $2"
  else
    echo "FAIL: $1 differs from $2"
    diff "$tmp" "$2" | head -20
    fail=1
  fi
  rm -f "$tmp"
}

check calculators/asml_valuation_v2_template.py examples/asml_step0_output.txt
check calculators/toyota_valuation_v2_template.py examples/toyota_step0_output.txt
check calculators/lvmh_valuation_v3_template.py examples/lvmh_step0_output.txt
check calculators/mindray_valuation_v2_template.py examples/mindray_step0_output.txt

if [ "$fail" -ne 0 ]; then
  echo "VERIFY FAILED"
  exit 1
fi
echo "VERIFY PASSED: all 4 calculators match their Step 0 outputs"
