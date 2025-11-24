#!/bin/bash

echo "Updating system..."
sudo apt update && sudo apt upgrade -y

echo "Installing system dependencies (TTS, Audio, Curl)..."
sudo apt install -y curl git python3-venv espeak portaudio19-dev libasound2-dev

# Ollama Setup
if ! command -v ollama &> /dev/null; then
    echo "Installing Ollama..."
    curl -fsSL https://ollama.com/install.sh | sh
else
    echo "Ollama already installed."
fi

echo "Pulling Phi-3 Mini model..."
ollama pull phi3:mini

echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "Setup Complete!"
echo "1. Edit 'config.py' with your API keys."
echo "2. Run './run_agent.sh' to start."
