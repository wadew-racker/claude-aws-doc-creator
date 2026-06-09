#!/bin/bash

# clean.sh - Removes all files from the input/ and output/ directories

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Cleaning input/ and output/ directories..."

# Remove files from scratch/
if [ -d "$SCRIPT_DIR/scratch" ]; then
  rm -f "$SCRIPT_DIR/scratch/"*
  echo "✓ Cleared scratch/"
else
  echo "⚠ scratch/ directory not found, skipping."
fi

# Remove files from output/
if [ -d "$SCRIPT_DIR/output" ]; then
  rm -f "$SCRIPT_DIR/output/"*
  echo "✓ Cleared output/"
else
  echo "⚠ output/ directory not found, skipping."
fi

echo "Done."
