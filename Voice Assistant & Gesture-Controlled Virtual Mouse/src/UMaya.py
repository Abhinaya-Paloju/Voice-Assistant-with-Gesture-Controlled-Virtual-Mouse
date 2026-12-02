
import pyttsx3
import speech_recognition as sr
import datetime
import subprocess
import time
import os
import sys
import psutil
from pynput.keyboard import Key, Controller as KeyController
from threading import Thread
import pyautogui
import webbrowser
import pygetwindow as gw
from Gesture_Controller import GestureController  # Must be in same folder

# ----------------- DEBUG: List Microphones -----------------
print("🎤 Available microphones:")
for i, mic in enumerate(sr.Microphone.list_microphone_names()):
    print(f"{i}: {mic}")

# -------------Object Initialization---------------
r = sr.Recognizer()
keyboard = KeyController()
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

# ------------------Functions----------------------

def reply(audio):
    print(f"🤖 {audio}")
    engine.say(audio)
    engine.runAndWait()

def wish():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        reply("Good Morning!")
    elif hour < 18:
        reply("Good Afternoon!")   
    else:
        reply("Good Evening!")  
    reply("I am Maya. How may I help you?")

def record_audio():
    with sr.Microphone() as source:
        r.energy_threshold = 400
        r.dynamic_energy_threshold = True
        r.adjust_for_ambient_noise(source, duration=1)
        print("🎙️ Listening...")
        try:
            audio = r.listen(source, timeout=7, phrase_time_limit=7)
        except sr.WaitTimeoutError:
            print("⌛ Timeout: No speech detected.")
            return ""

        try:
            voice_data = r.recognize_google(audio)
            print("✅ You said:", voice_data)
            return voice_data.lower()
        except sr.UnknownValueError:
            print("❌ Could not understand audio")
            return ""
        except sr.RequestError:
            print("🌐 No Internet connection or service error.")
            return ""

def close_app_by_name(app_name):
    app_name = app_name.lower()

    try:
        # Try closing directly
        os.system(f"taskkill /f /im {app_name}.exe")
        reply(f"Closed {app_name}")
    except Exception as e:
        print("Error:", e)
        reply("I couldn't close that application.")



    

# Global memory for last opened
last_opened = None

def respond(voice_data):
    global last_opened
    voice_data = voice_data.replace('maya', '').strip()

    if 'hello' in voice_data:
        wish()
    elif 'what is your name' in voice_data:
        reply('My name is Maya!')
    elif 'date' in voice_data:
        reply(datetime.date.today().strftime("%B %d, %Y"))
    elif 'time' in voice_data:
        reply(str(datetime.datetime.now()).split(" ")[1].split('.')[0])
    elif 'thank you' in voice_data:
        reply("You're welcome!")
    elif 'search' in voice_data:
        try:
            query = voice_data.split('search', 1)[-1].strip()
            if query:
                url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
                edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
                subprocess.Popen([edge_path, url])
                reply(f"Searching for {query}")
                last_opened = "search"
            else:
                reply("What should I search?")
        except Exception as e:
            print("⚠️ Search error:", e)
            reply("Sorry, I couldn't search.")
    elif 'open' in voice_data:
        app_name = voice_data.split('open', 1)[-1].strip().lower()

        if not app_name:
            reply("What should I open?")
            return

        # Known Windows system apps
        system_apps = {
            "calculator": "calc",
            "notepad": "notepad",
            "paint": "mspaint",
            "command prompt": "cmd",
            "file explorer": "explorer",
            "explorer": "explorer",
            "control panel": "control"
        }

        edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

        # 1️⃣ If system app → open locally
        if app_name in system_apps:
            os.system(f"start {system_apps[app_name]}")
            reply(f"Opening {app_name}")
            last_opened = app_name
            return

        # 2️⃣ Otherwise → open as website
        try:
            url = f"https://www.{app_name.replace(' ', '')}.com"
            subprocess.Popen([edge_path, url])
            reply(f"Opening {app_name} online")
            last_opened = app_name
        except Exception as e:
            print("Error:", e)
            reply("Sorry, I couldn't open that.")

    elif 'close maps' in voice_data:
        close_google_maps()

    elif 'close tab' in voice_data:
        pyautogui.hotkey('ctrl', 'w')
        reply("Closed current tab")

    elif 'close' in voice_data:
        app_name = voice_data.replace('close', '').strip().lower()

        system_apps = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
            "paint": "mspaint.exe",
            "command prompt": "cmd.exe"
        }

        # 🔴 SYSTEM APP CLOSE
        if app_name in system_apps:
            os.system(f"taskkill /f /im {system_apps[app_name]}")
            reply(f"Closed {app_name}")
            return

        # 🌐 WEBSITE TAB CLOSE
        if app_name:
            close_website(app_name)
        else:
            reply("What should I close?")

        
    
    

    elif 'copy' in voice_data:
        with keyboard.pressed(Key.ctrl):
            keyboard.press('c')
            keyboard.release('c')
        reply("Copied.")
    elif 'paste' in voice_data:
        with keyboard.pressed(Key.ctrl):
            keyboard.press('v')
            keyboard.release('v')
        reply("Pasted.")

    elif 'where is' in voice_data or 'locate' in voice_data or 'location' in voice_data:
        try:
            location = ""

            if 'where is' in voice_data:
                location = voice_data.split('where is', 1)[-1].strip()

            elif 'locate' in voice_data:
                location = voice_data.split('locate', 1)[-1].strip()

            elif 'location' in voice_data:
                location = voice_data.split('location', 1)[-1].strip()

            if not location:
                reply("Which place are you looking for?")
                location = record_audio()

            if location:
                maps_url = f"https://www.google.com/maps/search/{location.replace(' ', '+')}"
                webbrowser.open(maps_url)
                reply(f"Showing location for {location}")
            else:
                reply("Sorry, I didn't catch the location.")

        except Exception as e:
            print("⚠️ Location error:", e)
            reply("Sorry, I couldn't find that location.")
    
    
    elif 'exit' in voice_data or 'terminate' in voice_data:
        GestureController.gc_mode = 0
        reply("Exiting. Goodbye!")
        sys.exit()
    else:
        reply("I'm not programmed to handle that yet.")
def close_website(site_name):
    found = False

    for win in gw.getAllWindows():
        title = win.title.lower()

        if site_name.lower() in title:
            try:
                if win.isMinimized:
                    win.restore()

                win.activate()
                time.sleep(1)
                pyautogui.hotkey('ctrl', 'w')

                reply(f"Closed {site_name}")
                found = True
                break
            except:
                continue

    if not found:
        reply(f"{site_name} is not open")

def close_google_maps():
    for win in gw.getAllWindows():
        title = win.title.lower()

        if "google maps" in title or "maps" in title:
            try:
                if win.isMinimized:
                    win.restore()

                win.activate()
                time.sleep(1)
                pyautogui.hotkey('ctrl', 'w')

                reply("Closed Google Maps tab")
                return
            except:
                continue

    reply("Google Maps is not open")


# ------------------Thread Starters--------------------

def start_gesture_controller():
    gc = GestureController()
    gc.start()

# ------------------Main--------------------

def main():
    Thread(target=start_gesture_controller, daemon=True).start()
    wish()
    while True:
        voice_data = record_audio()
        if 'maya' in voice_data:
            try:
                respond(voice_data)
            except SystemExit:
                break
            except Exception as e:
                print("⚠️ Error in command:", e)

if __name__ == "__main__":
    main()
