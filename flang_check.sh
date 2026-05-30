#!/bin/bash

echo "=================================="
echo "Running Flang Compilation"
echo "=================================="

flang-new "$1" -c

echo ""
echo "=================================="
echo "Running Interface Checker"
echo "=================================="

./src_final/driver.sh "$1" "$2"
