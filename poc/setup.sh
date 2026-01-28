#!/bin/bash

# Exit on error
set -e

echo "Checking for Homebrew..."
if ! command -v brew &> /dev/null; then
    echo "Homebrew not found. Please install Homebrew first: https://brew.sh/"
    exit 1
fi

echo "Installing portaudio (required for PyAudio)..."
brew install portaudio

echo "Creating virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Upgrading pip..."
pip install --upgrade pip

echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "Setup complete!"
echo "To run the script, use:"
echo "source venv/bin/activate"
echo "python grok-assitant-interface.py"
