#!/bin/bash
# Ensure Ollama is running
if ! pgrep -x "ollama" > /dev/null; then
    echo "Starting Ollama server..."
    ollama serve &
    sleep 5 
fi

# Run the agent
python agent.py
