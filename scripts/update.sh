#!/bin/sh
# Run when updating prod server
set -e
echo "Updating Website"

# Enter venv
echo "Entering venv"
workon .venv

# Pull from prod branch
echo "Pulling Changes"
git fetch --depth 1
git reset --hard origin/prod

# Run deploy script
echo "Updating System"
./scripts/deploy.sh

# Restart the server
echo "Restarting Server..."
touch "/var/www/${USER}_pythonanywhere_com_wsgi.py"

echo "Update Complete."
