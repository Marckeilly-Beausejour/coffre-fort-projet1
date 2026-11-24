import machine
import time
from Pins import Pins
from machine import ADC, SPI
from mfrc522 import MFRC522
#include <LiquidCrystal.h>

# ========= [Assignation de variable] =========

# Capteur RFID
rfid = MFRC522(
    Pins.D13, # SCK
    Pins.D11, # MOSI
    Pins.D12, # MISO
    Pins.D9, # RST
    Pins.D10 # CS/SDA
)

# Servo
servo =  machine.Pin(Pins.D2, machine.Pin.OUT)

# Buzzer
buzzer =  machine.Pin(Pins.D6, machine.Pin.OUT)
# .value(0 ou 1) pour utiliser

# Reed Switch
reed_switch =  machine.Pin(Pins.D7, machine.Pin.IN)

# Traffic Light
TL_Vert =  machine.Pin(Pins.D3, machine.Pin.OUT)
TL_Jaune =  machine.Pin(Pins.D4, machine.Pin.OUT)
TL_Rouge =  machine.Pin(Pins.D5, machine.Pin.OUT)

# Écran
ecran_SDA =  machine.Pin(Pins.A4, machine.Pin.OUT)
ecran_SCL =  machine.Pin(Pins.A5, machine.Pin.OUT)

# Potentiomètre
potentiometre = ADC(Pins.A0)
potentiometre.atten(ADC.ATTN_11DB)

authorized = []

while True:
    (stat, tag_type) = rfid.request(rfid.REQIDL)

    if stat == rfid.OK:
        print("Carte détectée")

        (stat, uid) = rfid.anticoll()

        if stat == rfid.OK:
            print("UID =", uid)
            if uid == authorized:
                print("Autorisé")
            else:
                buzzer.value(1)
                time.sleep(0.2)
                buzzer.value(0)
    time.sleep(0.2)