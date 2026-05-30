#!/bin/bash

echo "=================================="
echo "Running ALL Flang Interface Tests"
echo "=================================="

for dir in tests/test*
do
    echo ""
    echo "----------------------------------"
    echo "Running $dir"
    echo "----------------------------------"

    echo "[1] Flang Compilation"

    flang-new "$dir/caller.f90" -c

    echo ""
    echo "[2] Running Interface Checker"

    ./src_final/driver.sh "$dir/caller.f90" "$dir/callee.f90"

done
