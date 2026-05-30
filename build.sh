#!/bin/bash

echo "Checking Flang Interface Support"

~/llvm-project-main/build/bin/flang --help | grep interfaces
