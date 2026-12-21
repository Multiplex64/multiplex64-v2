#!/bin/sh
# Remove development-only files and directories

# Remove development folders
rm -rf .github/
rm -rf .vscode/
rm -rf .githooks/

# Remove markdown files
rm -f README.md

# Remove example files
rm -f .env.dev.example
rm -f .env.prod.example

# Remove scripts
rm -f scripts/setup.sh
rm -f scripts/subtree.sh
rm -f scripts/test-dev.sh

# Move pythonanywhere scripts
cp deploy/pythonanywhere/update.sh scripts/update.sh

# Remove deploy folder
rm -rf deploy/

# Remove this file
rm -- "$0"
