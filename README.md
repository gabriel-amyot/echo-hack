# Pi Local Voice Assistant

**Project Goal:** A private, completely local voice assistant running on a Raspberry Pi. It replaces the brain of an old smart speaker (Echo Dot/Google Home) with an open-source LLM (Phi-3 Mini or Gemma-2) capable of natural conversation, controlling music (Spotify), searching the web (DuckDuckGo), and fetching weather.

## Architecture
- **Brain:** [Ollama](https://ollama.com/) running locally.
- **Model:** Microsoft Phi-3 Mini (3.8B) or Google Gemma-2 (2B).
- **Agent:** Python script handling intent detection and tool calling.
- **Tools:**
  - **Weather:** OpenWeatherMap API.
  - **Music:** Spotify API (Spotipy).
  - **Search:** DuckDuckGo (Privacy-focused, no key).
  - **TTS:** pyttsx3 (Offline text-to-speech).

## Prerequisites
See [HARDWARE.md](HARDWARE.md) for detailed build lists (Budget vs Recommended).

## Installation
1. **System Setup:**
   Run the installation script to set up Ollama, system dependencies, and Python environment.
   ```bash
   chmod +x install_agent_deps.sh
   ./install_agent_deps.sh
   ```

2. **Configuration:**
   Create a `config.py` file with your API keys:
   ```python
   SPOTIFY_CLIENT_ID = '...'
   SPOTIFY_CLIENT_SECRET = '...'
   SPOTIFY_REDIRECT_URI = 'http://localhost:8888/callback'
   OPENWEATHER_API_KEY = '...'
   ```

3. **Running the Agent:**
   ```bash
   ./run_agent.sh
   ```

## Usage
- **Chat:** "Why is the sky blue?"
- **Weather:** "Weather in Montreal?" or "Forecast for tomorrow."
- **Search:** "Search for Raspberry Pi projects."
- **Music:** "Start playlist Chill Vibes."
- **Exit:** "Exit"

## Legacy / Alternative
The folder also contains `grok-assitant-interface.py` which uses Selenium to automate the Grok web interface. This is a heavier approach dependent on internet connectivity and cloud services.