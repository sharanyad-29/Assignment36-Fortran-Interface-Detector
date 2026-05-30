# Implementation

## LLVM Flang Integration

Added:

CheckCrossTUInterfaces();

inside:

flang/lib/Semantics/semantics.cpp

## Frontend Driver Option

Added:

-fcheck-interfaces

inside:

clang/include/clang/Options/FlangOptions.td

## Signature Extractor

File:

src_final/extract_signatures.py

Responsibilities:

* Parse procedure definitions
* Extract argument metadata
* Store signatures in signatures.db

## Validator

File:

src_final/validate.py

Responsibilities:

* Parse call sites
* Compare caller and callee signatures
* Report mismatches

## Supported Checks

* Type mismatch
* Argument count mismatch
* Rank mismatch
* Missing procedure detection
* Duplicate procedure detection

## Additional Features

* Statistics generation
* Optimization suggestions
* 50 multi-file test cases
