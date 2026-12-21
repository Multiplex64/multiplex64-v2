#!/bin/sh
# Run when updating prod server
set -e
git fetch --depth 1
git reset --hard origin/prod
./scripts/deploy.sh
touch "~/Multiplex64/config/wsgi.py"
