#!/bin/bash

echo "Updating system..."
sudo apt-get update

echo "Installing Audio Dependencies (PortAudio & ALSA)..."
sudo apt-get install -y python3-pyaudio portaudio19-dev libasound2-dev

echo "Installing Chromium Browser and Webdriver..."
sudo apt-get install -y chromium-browser chromium-chromedriver

echo "Installing Virtual Display (Xvfb) dependencies..."
sudo apt-get install -y xvfb

echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "Setup complete. Ensure your microphone is set up in raspi-config."
