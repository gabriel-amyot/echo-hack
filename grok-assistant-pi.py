import threading
import time
import ssl
import os
import sys
import shutil
import speech_recognition as sr
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Optional: Use PyVirtualDisplay to run "headless" without triggering bot detection
try:
    from pyvirtualdisplay import Display
    HAS_DISPLAY_LIB = True
except ImportError:
    HAS_DISPLAY_LIB = False
    print("Warning: pyvirtualdisplay not found. Browser will open visibly.")

# Fix for SSL certificate verify failed
ssl._create_default_https_context = ssl._create_unverified_context

# Setup recognizer
r = sr.Recognizer()

# Wake word and goodbye phrases
WAKE_WORD = "echo start"
GOODBYE_WORD = "goodbye echo"

def get_chromium_path():
    """Attempt to find the Chromium binary on Raspberry Pi / Linux."""
    # Common paths for Chromium on Linux/Raspberry Pi
    paths = [
        "/usr/bin/chromium-browser",
        "/usr/bin/chromium",
        "/usr/lib/chromium-browser/chromium-browser"
    ]
    for path in paths:
        if os.path.exists(path):
            return path
    return None

def listen_for_wake_word(source):
    print("Listening for wake word...")
    try:
        # Adjusting timeout to None to listen indefinitely in background
        audio = r.listen(source, timeout=None) 
        
        # Use simpler recognition first to save bandwidth/latency if possible, 
        # currently sticking to Google for PoC.
        text = r.recognize_google(audio).lower()
        print(f"DEBUG: I heard: '{text}'")
        
        if WAKE_WORD in text:
            print("Wake word detected! Starting Grok.")
            start_grok_session(source)
    except sr.UnknownValueError:
        # print("DEBUG: Noise detected.")
        pass
    except sr.RequestError as e:
        print(f"Speech service error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

def start_grok_session(source):
    display = None
    if HAS_DISPLAY_LIB:
        print("Starting virtual display (Xvfb)...")
        display = Display(visible=0, size=(1280, 720))
        display.start()

    print("Launching Chromium (Undetected)...")
    
    options = uc.ChromeOptions()
    
    # Important: Point to the installed Chromium binary on the Pi
    chromium_path = get_chromium_path()
    if chromium_path:
        print(f"Using Chromium binary at: {chromium_path}")
        options.binary_location = chromium_path
    else:
        print("Chromium binary not found in standard paths. Trying default...")

    # Performance tweaks for Pi
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    
    # Create a persistent profile directory
    profile_dir = os.path.join(os.getcwd(), "chrome_profile_pi")
    os.makedirs(profile_dir, exist_ok=True)
    
    try:
        # version_main needs to match the major version of the installed chromium-browser
        # On generic Pi setup, it's usually safe to let uc handle it or specify if it fails.
        driver = uc.Chrome(options=options, user_data_dir=profile_dir)
        driver.get("https://grok.com") 

        # Wait for page load
        print("Waiting for page load...")
        
        wait = WebDriverWait(driver, 20)
        voice_button_xpath = '//button[@aria-label="Enter voice mode"]'
        
        max_retries = 5
        for i in range(max_retries):
            try:
                print(f"Attempt {i+1}/{max_retries} to click voice button...")
                voice_button = wait.until(EC.element_to_be_clickable((By.XPATH, voice_button_xpath)))
                voice_button.click()
                print("Voice button clicked successfully.")
                break
            except Exception as e:
                print(f"Retry {i+1} failed: {e}")
                time.sleep(2)
        else:
            print("Failed to click voice button.")
            if display: display.stop()
            return

        print("Grok session started. Say 'goodbye grok' to end.")
        listen_for_goodbye_loop(source, driver)

    except Exception as e:
        print(f"Error during session: {e}")
    finally:
        print("Closing session...")
        try:
            driver.quit()
        except:
            pass
        if display:
            display.stop()

def listen_for_goodbye_loop(source, driver):
    print("Listening for 'goodbye grok'...")
    while True:
        try:
            audio = r.listen(source, timeout=1, phrase_time_limit=5)
            text = r.recognize_google(audio).lower()
            print(f"DEBUG (Session): I heard: '{text}'")
            if GOODBYE_WORD in text:
                print("Goodbye detected! Ending session.")
                break
        except sr.WaitTimeoutError:
            continue 
        except sr.UnknownValueError:
            pass
        except Exception:
            pass

if __name__ == "__main__":
    # List Microphones to help debug on Pi
    print("Available Audio Inputs:")
    for index, name in enumerate(sr.Microphone.list_microphone_names()):
        print(f"  Microphone with name \"{name}\" found for `Microphone(device_index={index})`")

    # You might need to set device_index manually on Pi if the default isn't correct
    # e.g., source = sr.Microphone(device_index=1)
    with sr.Microphone() as source:
        print("Adjusting for ambient noise... Please remain silent for a moment.")
        r.adjust_for_ambient_noise(source, duration=2)
        print(f"Ready. Say '{WAKE_WORD}'")
        
        while True:
            listen_for_wake_word(source)
