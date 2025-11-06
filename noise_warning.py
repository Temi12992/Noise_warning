import sounddevice as sd
import numpy as np
import pyttsx3
import time

# Initialize voice engine
engine = pyttsx3.init()
engine.setProperty('rate', 165)

# Settings
THRESHOLD = 1.2      
DURATION = 0.7       
COOLDOWN = 10         

last_warning_time = 0
loud_start_time = None

def callback(indata, frames, time_info, status):
    global last_warning_time, loud_start_time
    volume_norm = np.linalg.norm(indata) 
    current_time = time.time()

    # Detect loud sustained sound
    if volume_norm > THRESHOLD:
        if loud_start_time is None:
            loud_start_time = current_time
        elif (current_time - loud_start_time) >= DURATION and (current_time - last_warning_time) >= COOLDOWN:
            print(f"🔊 Loud sustained noise detected: {volume_norm:.2f}")
            engine.say("Stop making noise please.")
            engine.runAndWait()
            last_warning_time = current_time
            loud_start_time = None
    else:
        loud_start_time = None 

# Start microphone monitoring
print("🎧 Listening for *very loud* sounds... Press Ctrl+C to stop.")
with sd.InputStream(callback=callback):
    while True:
        time.sleep(0.1)
