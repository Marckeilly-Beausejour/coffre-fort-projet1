<<<<<<< HEAD
import machine 
=======
import machine
import os
>>>>>>> 7a1a33c0093cba3bf0fc0b546739cb36ecc6008c
import time
from Pins import Pins
from machine import ADC, SoftSPI
from mfrc522 import MFRC522
#include <LiquidCrystal.h>

# ========= [Assignation de variable] =========

# Servo
<<<<<<< HEAD
servo =  machine.Pin(Pins.D5)
servo_pwn =machine.PWM(servo)
servo_pwn.freq(50)
=======
servo =  machine.Pin(Pins.D2, machine.Pin.OUT)
>>>>>>> 7a1a33c0093cba3bf0fc0b546739cb36ecc6008c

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
<<<<<<< HEAD
potentiometre =  machine.Pin(Pins.A0)
"""
servo monteur 

try :
    servo_pwn.duty(25)
    time.sleep(2)

    servo_pwn.duty(77)
    time.sleep(2)

    servo_pwn.duty(25)
    time.sleep(2)
    
except KeyboardInterrupt:
    servo_pwn.duty()
"""
 

cur = reed_switch.value()
prev = cur
"""
#Reed switch 
"""
while True:
    cur = reed_switch.value()

    if prev == 0 and cur == 1:
        print("Porte ouverte")
    else:
        print("Porte fermee")

    prev = cur
    time.sleep(0.1)





=======
potentiometre = ADC(Pins.A0)
potentiometre.atten(ADC.ATTN_11DB)

authorized = []

last_no_card_message = time.ticks_ms()


def run():
    print(os.uname())
    spi = SoftSPI(
        baudrate=100000,
        polarity=0,
        phase=0,
        sck=machine.Pin(Pins.D13),
        mosi=machine.Pin(Pins.D11),
        miso=machine.Pin(Pins.D12),
    )
    reader = MFRC522(spi=spi, gpioRst=Pins.D9, gpioCs=Pins.D10) # reset and SDA

    version = reader._rreg(0x37)
    print("MFRC522 version: 0x{:02X}".format(version))
    if version in (0x00, 0xFF):
        raise RuntimeError(
            "RC522 not responding (version 0x{:02X}); check power and SPI wiring".format(version)
        )

    print("RC522 ready. Hold one 4-byte UID tag near the reader.")
    while True:
        status, _ = reader.request(reader.REQALL)
        print("Status:", status)
        if status == reader.OK:
            status, serial = reader.anticoll()
            if status == reader.OK:
                if serial[0] == 0x88:
                    print("This tag has a longer UID; this example supports 4-byte UIDs only.")
                else:
                    print("UID:", " ".join("{:02X}".format(byte) for byte in serial[:4]))
            else:
                print("Tag detected but UID could not be read; try one tag at a time.")
            time.sleep(1)
        else:
            time.sleep(0.1)


if __name__ == "__main__":
    run()
>>>>>>> 7a1a33c0093cba3bf0fc0b546739cb36ecc6008c
