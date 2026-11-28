#!/bin/sh
# Re-runs every computer check of the proof. Needs only python3 (standard library) and a C compiler.
# Usage:  sh code/run_all.sh            (about 1-2 minutes; output also saved to data/verification_output.txt)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(dirname "$HERE")"
OUT="$ROOT/data/verification_output.txt"
mkdir -p "$ROOT/data"
{
  echo "### verification run: $(date)"
  echo
  echo "### 1. generators agree with brute force (definition of B_n and A_n)"
  python3 "$HERE/ras.py"
  python3 "$HERE/mas.py"
  echo
  echo "### 2. Conjecture 7.3 numerically: |B_{n+1}(3121)| vs |A_n(221)| vs Cerbai's formula"
  python3 "$HERE/verify_counts.py" 9
  echo
  echo "### 3. direct C enumeration of B_N(3121), N <= 15 (compare with A368636(N-1))"
  cc -O2 -o "$HERE/enum3121" "$HERE/enum3121.c"
  "$HERE/enum3121" 15
  echo
  echo "### 4. structural lemmas and the bijection of Section 2"
  python3 "$HERE/verify_structure.py"
  echo
  echo "### 5. EGF system of Section 3 vs brute force"
  python3 "$HERE/verify_words.py"
  echo
  echo "### 6. Borel-Laplace lemmas of Sections 4-5 on truncated series"
  python3 "$HERE/verify_laplace.py"
  echo
  echo "### 7. the final generating-function identity, coefficients t^1..t^30"
  python3 "$HERE/verify_identity.py" 31
} 2>&1 | tee "$OUT"
