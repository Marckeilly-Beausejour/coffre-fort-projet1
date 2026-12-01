import machine
import os
import time
from Pins import Pins
from machine import ADC, SoftSPI
from mfrc522 import MFRC522
#include <LiquidCrystal.h>

# ========= [Assignation de variable] =========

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