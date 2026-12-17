#!/bin/sh
# Run when cloning and initializing repository in dev
set -e

VENV_DIR=".venv"

# 1. Create virtual environment if it doesn't exist
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment in $VENV_DIR..."
    python3 -m venv "$VENV_DIR"
else
    echo "Virtual environment already exists."
fi

echo "Installing dependencies..."
./scripts/deploy.sh
git config core.hooksPath .githooks

echo "Setup complete!"
echo "To activate the virtual environment in your terminal, run:"
echo "  source $VENV_DIR/bin/activate"