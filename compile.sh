#!/bin/bash

# Script to compile a single LaTeX file without generating all dependencies
# Usage: ./compile.sh <path_to_tex_file>

if [ -z "$1" ]; then
    echo "Usage: $0 <path_to_tex_file>"
    exit 1
fi

TEX_FILE="$1"
TEX_DIR=$(dirname "$TEX_FILE")
TEX_BASE=$(basename "$TEX_FILE")

# Check if the file exists
if [ ! -f "$TEX_FILE" ]; then
    echo "Error: File '$TEX_FILE' not found."
    exit 1
fi

# Make sure we're using the absolute directory to correctly set TEXINPUTS
ROOT_DIR=$(pwd)
export TEXINPUTS="$ROOT_DIR/templates:$ROOT_DIR::"

echo "Compiling $TEX_FILE..."
cd "$TEX_DIR" || exit 1
latexmk -pdf -interaction=nonstopmode -f "$TEX_BASE"
echo "Done compiling $TEX_FILE."
