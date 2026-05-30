# Fortran Implicit Interface Mismatch Detector

## Overview

This project extends LLVM Flang with support for cross-translation-unit interface validation for Fortran programs using implicit interfaces.

The tool detects:

* Type mismatches
* Argument count mismatches
* Rank mismatches
* Missing procedures
* Duplicate procedure definitions

Additional features:

* Statistics reporting
* Optimization suggestions
* Global signature database generation
* 50 multi-file test cases

## Build

```bash
./build.sh
```

## Run

```bash
./run.sh
```

## Results

* Total Test Cases: 50
* Total Errors Detected: 49
* Type Mismatches: 21
* Argument Count Mismatches: 12
* Missing Procedures: 5

## Repository Structure

* src_final/ : Extractor and validator
* tests/ : 50 test cases
* final_results.txt : Evaluation output
* build.sh : Build verification script
* run.sh : Test execution script
