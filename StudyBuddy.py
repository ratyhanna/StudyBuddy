import machine
import time
import neopixel

# --- Asetukset ---
SENSOR_PIN =       # Pinni, johon sensori on kytketty
BUZZER_PIN =       # Pinni, johon summeri on kytketty
NEO_PIN =          # Pinni, johon NeoPixelit on kytketty
NUM_PIXELS = 2

# Alustukset
sensor = machine.Pin(SENSOR_PIN, machine.Pin.IN)
buzzer = machine.Pin(BUZZER_PIN, machine.Pin.OUT)
pixels = neopixel.NeoPixel(machine.Pin(NEO_PIN), NUM_PIXELS)

# Aikavakiot (sekunteina testailua varten, muuta lopuksi 25*60 ja 5*60)
STUDY_TIME = 25 * 60
BREAK_TIME = 5 * 60

def set_colors(r, g, b):
    for i in range(NUM_PIXELS):
        pixels[i] = (r, g, b)
    pixels.write()

def alarm(state):
    if state:
        buzzer.value(1)
        set_colors(255, 0, 0) # Punainen vilkku
    else:
        buzzer.value(0)

def phone_present():
    # Huom: Jotkut sensorit antavat 0 kun kohde on lähellä. 
    # Jos koodi toimii päinvastoin, vaihda tämä: return sensor.value() == 0
    return sensor.value() == 1

while True:
    # 1. ODOTUSTILA: Odotetaan että puhelin lasketaan paikalle
    set_colors(0, 0, 100) # Sininen valo odottaessa
    while not phone_present():
        time.sleep(0.1)

    # 2. OPISKELUJAKSO (25 min)
    start_time = time.time()
    while time.time() - start_time < STUDY_TIME:
        if not phone_present():
            alarm(True) # Hälytys päälle jos puhelin otetaan pois
        else:
            alarm(False)
            set_colors(0, 200, 0) # Vihreä valo kun kaikki kunnossa
        time.sleep(0.1)

    # 3. TAUKOJAKSO (5 min)
    alarm(False)
    set_colors(200, 100, 0) # Oranssi valo tauon merkiksi
    
    break_start = time.time()
    while time.time() - break_start < BREAK_TIME:
        # Tauon aikana puhelin saa olla pois, ei hälytystä
        time.sleep(1)

    # --- 4. TAUKO PÄÄTTYY: PAKOTA PUHELIN TAKAISIN ---
    
    # Huudetaan summeria niin kauan, kunnes puhelin on taas sensorilla
    while not phone_present():
        alarm(True)  # Summeri huutaa ja valot vilkkuu punaisena
        time.sleep(0.5)
        # Tehdään hälytyksestä "sykkivä", jotta se on ärsyttävämpi
        buzzer.value(0)
        time.sleep(0.5)
    
    alarm(False) # Sammutetaan hälytys, kun puhelin tunnistettu