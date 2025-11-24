import subprocess
import json
import pyttsx3
from duckduckgo_search import DDGS
import spotipy
from spotipy.oauth import CacheFileHandler
import requests
import sys
import os

# Load configuration
try:
    from config import SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET, SPOTIFY_REDIRECT_URI, OPENWEATHER_API_KEY
except ImportError:
    print("Error: config.py not found or missing keys. Please copy config.py and add your API keys.")
    sys.exit(1)

# Init TTS
try:
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
except Exception as e:
    print(f"Warning: TTS initialization failed: {e}. Running in text-only mode.")
    engine = None

def speak(text):
    if engine:
        engine.say(text)
        engine.runAndWait()

# Ollama chat function
def chat_with_ollama(prompt):
    try:
        # Using phi3:mini as default, fallbacks handled by user pulling model
        result = subprocess.run(['ollama', 'run', 'phi3:mini', prompt], capture_output=True, text=True)
        return result.stdout.strip()
    except FileNotFoundError:
        return "Error: Ollama is not installed or not in PATH."

# Web search (light "browsing")
def web_search(query):
    try:
        with DDGS() as ddgs:
            results = [r for r in ddgs.text(query, max_results=3)]
        if not results:
            return f"No results found for '{query}'."
        summary = "\n".join([f"{r['title']}: {r['body']}" for r in results])
        return f"Quick web info on '{query}':\n{summary}"
    except Exception as e:
        return f"Search failed: {e}"

# Weather fetch
def get_weather(location, date_day='none'):
    if not OPENWEATHER_API_KEY or 'your_' in OPENWEATHER_API_KEY:
        return "Weather API key not configured."

    base_url = "https://api.openweathermap.org/data/2.5/weather" if date_day == 'none' else "https://api.openweathermap.org/data/2.5/forecast"
    params = {
        'q': location,
        'appid': OPENWEATHER_API_KEY,
        'units': 'metric'
    }
    
    try:
        response = requests.get(base_url, params=params)
        if response.status_code == 200:
            data = response.json()
            if date_day == 'none':
                temp = data['main']['temp']
                desc = data['weather'][0]['description']
                return f"Current weather in {location}: {desc}, {temp}°C. Feels like {data['main']['feels_like']}°C."
            else:
                # Simple daily summary (forecast endpoint returns 3h intervals)
                daily = data['list'][0] 
                return f"Forecast for {location}: {daily['weather'][0]['description']}, {daily['main']['temp']}°C."
        else:
            return f"Couldn't fetch weather for {location} (Status: {response.status_code})."
    except Exception as e:
        return f"Weather request failed: {e}"

# Spotify setup
try:
    cache_handler = CacheFileHandler('.spotify_token_cache')
    sp = spotipy.Spotify(client_id=SPOTIFY_CLIENT_ID, client_secret=SPOTIFY_CLIENT_SECRET,
                        redirect_uri=SPOTIFY_REDIRECT_URI, cache_handler=cache_handler)
except Exception as e:
    print(f"Warning: Spotify init failed: {e}")
    sp = None

def start_spotify_playlist(name):
    if not sp:
        return "Spotify is not configured."
    
    try:
        results = sp.search(q='playlist:' + name, type='playlist', limit=1)
        if results['playlists']['items']:
            playlist = results['playlists']['items'][0]
            sp.start_playback(context_uri=playlist['uri'])
            return f"Started playlist: {playlist['name']} by {playlist['owner']['display_name']}"
        else:
            return "No playlist found—try a different name."
    except Exception as e:
        return f"Spotify error: {e}"

# Main loop
if __name__ == "__main__":
    print("Agent ready! Examples: 'Weather in NYC', 'Search Pi tips', 'Start playlist jazz', 'Forecast tomorrow London'.")
    
    while True:
        try:
            user_input = input("You: ").strip()
        except KeyboardInterrupt:
            break
            
        if user_input.lower() in ['exit', 'quit']:
            break

        # Intent detection
        input_lower = user_input.lower()
        
        if any(word in input_lower for word in ['weather', 'temperature', 'forecast']):
            # Basic location extraction
            if ' in ' in input_lower:
                location = input_lower.split(' in ')[-1].split('?')[0].strip()
            elif ' for ' in input_lower:
                location = input_lower.split(' for ')[-1].split('?')[0].strip()
            else:
                location = 'Montreal' # Default or prompt user
            
            date_day = 'tomorrow' if 'tomorrow' in input_lower else 'none'
            response = get_weather(location, date_day)
            
        elif 'search' in input_lower or 'browse' in input_lower:
            query = user_input.replace('search', '').replace('browse', '').strip()
            response = web_search(query)
            
        elif 'start playlist' in input_lower:
            playlist_name = user_input.replace('start playlist', '').strip()
            response = start_spotify_playlist(playlist_name)
            
        else:
            # Default to LLM
            response = chat_with_ollama(user_input)

        print(f"Agent: {response}")
        speak(response)
