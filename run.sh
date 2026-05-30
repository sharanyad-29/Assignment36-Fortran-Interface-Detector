#!/bin/bash

cd "$(dirname "$0")"

for i in {1..50}
do
    testnum=$(printf "%02d" $i)

    echo "================================="
    echo "TEST $testnum"
    echo "================================="

    python3 src_final/extract_signatures.py \
    tests/test${testnum}/callee.f90

    python3 src_final/validate.py \
    tests/test${testnum}/caller.f90

    echo ""
done
