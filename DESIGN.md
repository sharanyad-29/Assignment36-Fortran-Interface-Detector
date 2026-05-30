# Design

## Problem Statement

Fortran allows procedure calls without explicit interfaces. As a result, caller and callee may disagree on argument types, counts, or dimensions.

These errors often remain undetected until runtime.

## Proposed Solution

The project performs cross-translation-unit analysis.

### Phase 1: Signature Extraction

Procedure definitions are scanned from all source files.

Information extracted:

* Procedure name
* Arguments
* Type
* Rank
* INTENT

### Phase 2: Global Signature Database

All extracted signatures are stored in a common database.

### Phase 3: Validation

Procedure calls are validated against the actual procedure definitions.

## Alternatives Considered

### Runtime Checking

Advantages:

* Accurate

Disadvantages:

* Requires execution
* Runtime overhead

### Link-Time Analysis

Advantages:

* Global visibility

Disadvantages:

* Complex implementation

### Static Analysis (Chosen)

Advantages:

* Fast
* Compile-time diagnostics
* Easy Flang integration
