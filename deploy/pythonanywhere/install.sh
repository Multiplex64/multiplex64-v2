#!/bin/bash
set -e

echo "Installing System Upgrade. \e[1mVerify in app configuration:\e[0m"
echo "Source code (optional)"
echo "Working directory"
echo "Virtualenv"
echo "Static files"
echo

cd ~/
SCRIPT_PATH="$(realpath "${BASH_SOURCE[0]}")"
export WORKON_HOME=$HOME/.virtualenvs
export VIRTUALENVWRAPPER_PYTHON=$(which python3)
source "$(which virtualenvwrapper.sh)"

# Clone repo
echo "Cloning Repository"
git clone --depth 1 --branch prod --single-branch https://github.com/Multiplex64/Multiplex64_v2 Multiplex64
echo -e "Successfully Cloned. \e[1mIt is now safe to set .env file.\e[0m"
echo

# Create venv
echo "Creating venv"
mkvirtualenv --python=/usr/bin/python3.13 .venv
echo

# Run setup script
echo "Setting Up Website"
cd ~/Multiplex64
./scripts/deploy.sh

# Wait for .env setup
read -p "\e[1mVerify .env file.\e[0m Then, press ENTER."
echo ""

# Set wsgi
echo "Setting WSGI"
cp ~/Multiplex64/config/wsgi.py "/var/www/${USER}_pythonanywhere_com_wsgi.py"

# Restart the server
echo "Starting Server"
touch "/var/www/${USER}_pythonanywhere_com_wsgi.py"

echo "Installation Complete!"
rm -- "$SCRIPT_PATH"
