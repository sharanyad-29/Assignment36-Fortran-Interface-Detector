#!/bin/bash

echo "Running interface checker..."

python3 src/extract_signatures.py $2
python3 src/validate.py $1
