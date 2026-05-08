import machine
import time
import neopixel

#Configuration
SENSOR_PIN = 16
BUZZER_PIN = 15
NEO_PIN = 4
NUM_PIXELS = 3

# Hardware Initialization
sensor = machine.Pin(SENSOR_PIN, machine.Pin.IN)
buzzer = machine.Pin(BUZZER_PIN, machine.Pin.OUT)
pixels = neopixel.NeoPixel(machine.Pin(NEO_PIN), NUM_PIXELS)

# Times (seconds)
STUDY_TIME = 1 * 60
BREAK_TIME = 1 * 60
WARNING_TIME = 20 # Kuinka monta sekuntia ennen loppua väri alkaa muuttua

def set_colors(r, g, b):
    for i in range(NUM_PIXELS):
        pixels[i] = (r, g, b)
    pixels.write()

def beep(times=1):
    for _ in range(times):
        buzzer.value(1)
        time.sleep(0.1)
        buzzer.value(0)
        time.sleep(0.1)

def phone_present():
    return sensor.value() == 0
time.sleep(2)
while True:
    # 1. standby state
    set_colors(0, 0, 50) # blue
    buzzer.value(0)

    while not phone_present():
        time.sleep(0.1)

    # 2. study state 25 min countdown
    start_time = time.time()
    while time.time() - start_time < STUDY_TIME:
        elapsed = time.time() - start_time
        remaining = STUDY_TIME - elapsed

        if not phone_present():
            # alarm state triggered if phone is removed during study
            buzzer.value(1)
            set_colors(255, 0, 0)
        else:
            buzzer.value(0)
            if remaining < WARNING_TIME:
                # color shift from yellow to red
                ratio = remaining / WARNING_TIME 
                r = int(255 * (1 - ratio)) # Punainen lisääntyy
                g = int(200 * ratio)       # Vihreä vähenee
                set_colors(r, g, 0)
            else:
                set_colors(0, 200, 0) #solid green
        
        time.sleep(0.1)

    # 3. break state
    beep(2) # two biibs for notigication
    set_colors(200, 100, 0) # Orange idicates break time
    
    break_start = time.time()
    while time.time() - break_start < BREAK_TIME:
        time.sleep(1)

    # 4. break is over
    while not phone_present():
        set_colors(255, 0, 0)
        buzzer.value(1)
        time.sleep(0.5)
        buzzer.value(0)
        time.sleep(0.5)leep(1)
