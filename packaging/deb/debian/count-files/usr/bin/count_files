#!/bin/bash

dir="${1:-/etc}"

if [ ! -d "$dir" ]; then
    echo "Error: $dir does not exist"
    exit 1
fi

files=$(find "$dir" -maxdepth 1 -type f 2>/dev/null | wc -l)
dirs=$(find "$dir" -maxdepth 1 -type d 2>/dev/null | wc -l)
links=$(find "$dir" -maxdepth 1 -type l 2>/dev/null | wc -l)

echo "Dir: $dir"
echo "Files: $files"
echo "Dirs: $((dirs - 1))"
echo "Symlinks: $links"
