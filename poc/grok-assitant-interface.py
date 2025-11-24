import threading
import time
import ssl
import os
import speech_recognition as sr
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Fix for SSL certificate verify failed on Mac
ssl._create_default_https_context = ssl._create_unverified_context

# Setup recognizer
r = sr.Recognizer()

# Wake word and goodbye phrases
WAKE_WORD = "echo start"
GOODBYE_WORD = "goodbye echo"

def listen_for_wake_word(source):
    print("Listening for wake word...")
    try:
        # Listen with a timeout so we don't hang indefinitely if there's just background noise
        audio = r.listen(source, timeout=None) 
        text = r.recognize_google(audio).lower()
        print(f"DEBUG: I heard: '{text}'")
        
        if WAKE_WORD in text:
            print("Wake word detected! Starting Grok.")
            start_grok_session(source)
    except sr.UnknownValueError:
        print("DEBUG: Audio detected but could not understand.")
    except sr.RequestError as e:
        print(f"Speech service error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

def start_grok_session(source):
    # Launch browser with undetected-chromedriver
    print("Launching Chrome (Undetected)...")
    options = uc.ChromeOptions()
    # options.add_argument("--headless=new") # Optional: headless
    
    # Create a persistent profile directory
    profile_dir = os.path.join(os.getcwd(), "chrome_profile")
    os.makedirs(profile_dir, exist_ok=True)
    
    # uc.Chrome handles the driver download automatically
    driver = uc.Chrome(options=options, user_data_dir=profile_dir)
    driver.get("https://grok.com") 

    try:
        # Wait for page load
        print("Waiting for page load...")
        
        # Attempt to click the voice button with retries to handle Cloudflare overlay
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
                if "element click intercepted" in str(e):
                    print("Click intercepted (likely Cloudflare). Waiting...")
                    time.sleep(2)
                else:
                    print(f"Could not click button: {e}")
                    # If it's a different error, maybe we shouldn't retry, but for now let's try
                    time.sleep(1)
        else:
            print("Failed to click voice button after multiple retries.")
            return

        print("Grok session started. Say 'goodbye grok' to end.")

        # Now listen for goodbye
        listen_for_goodbye_loop(source, driver)

    except Exception as e:
        print(f"Error during session: {e}")
    finally:
        print("Closing session...")
        try:
            driver.quit()
        except:
            pass

def listen_for_goodbye_loop(source, driver):
    print("Listening for 'goodbye grok'...")
    while True:
        try:
            # Check if driver is still open (basic check)
            driver.title 
        except:
            print("Browser closed.")
            break

        try:
            audio = r.listen(source, timeout=1, phrase_time_limit=5)
            text = r.recognize_google(audio).lower()
            print(f"DEBUG (Session): I heard: '{text}'")
            if GOODBYE_WORD in text:
                print("Goodbye detected! Ending session.")
                break
        except sr.WaitTimeoutError:
            continue # Keep listening
        except sr.UnknownValueError:
            pass
        except sr.RequestError:
            print("Speech service error.")
        except Exception:
            pass

if __name__ == "__main__":
    with sr.Microphone() as source:
        print("Adjusting for ambient noise... Please remain silent for a moment.")
        r.adjust_for_ambient_noise(source, duration=2)
        print("Ready.")
        
        while True:
            listen_for_wake_word(source)