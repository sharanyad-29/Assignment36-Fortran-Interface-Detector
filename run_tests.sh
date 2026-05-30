#!/bin/bash

echo "Running all test cases..."

for dir in tests/*; do
    echo "-------------------------"
    echo "Running $dir"
    ./src_final/driver.sh $dir/caller.f90 $dir/callee.f90
done
