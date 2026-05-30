#!/bin/bash

echo "Running FINAL interface checker..."

python3 src_final/extract_signatures.py $2
python3 src_final/validate.py $1
