#!/bin/sh
# Run tests on code
set -e

CONFIG_FILE=".gittrees"

if [[ ! -f "$CONFIG_FILE" ]]; then
    echo "Error: $CONFIG_FILE not found in repository root."
    exit 1
fi

# Ensure the working tree is clean before pulling subtrees
if [[ -n "$(git status --porcelain)" ]]; then
    echo "Error: Working tree is dirty. Commit or stash changes first."
    exit 1
fi

# Extract all subtree keys defined in .gittrees
subtrees=$(git config -f "$CONFIG_FILE" --get-regexp '^subtree\..*\.path$' | awk '{print $1}' | sed -e 's/^subtree\.//' -e 's/\.path$//')

for name in $subtrees; do
    path=$(git config -f "$CONFIG_FILE" "subtree.$name.path")
    url=$(git config -f "$CONFIG_FILE" "subtree.$name.url")
    branch=$(git config -f "$CONFIG_FILE" "subtree.$name.branch" || echo "main")

    echo "========================================"
    echo "Updating subtree: $path ($branch)"
    echo "========================================"

    git subtree pull --prefix="$path" "$url" "$branch" --squash
done

echo "All subtrees updated successfully!"