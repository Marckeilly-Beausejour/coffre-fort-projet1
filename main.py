import machine
import os
import time
from Pins import Pins
from machine import ADC, SoftSPI
from mfrc522 import MFRC522

from machine import Pin, SoftI2C
import ssd1306

# Exemple avec ESP32 : SDA = GPIO 21, SCL = GPIO 22
# (Sur Raspberry Pi Pico, utilisez par ex. sda=Pin(0), scl=Pin(1) ou Pin(4)/Pin(5))
i2c = SoftI2C(sda=Pins.A1, scl=Pins.A2)

oled = ssd1306.SSD1306_I2C(128, 32, i2c)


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

AUTHORIZED_UIDS = {"F3 A2 9D 13"}


def run():
    spi = SoftSPI(
        baudrate=100000,
        polarity=0,
        phase=0,
        servo =  machine.Pin(Pins.D2, machine.Pin.OUT),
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
        if status == reader.OK:
            status, serial = reader.anticoll()
            if status == reader.OK:
                if serial[0] == 0x88:
                    print("This tag has a longer UID; this example supports 4-byte UIDs only.")
                else:
                    uid_text = " ".join("{:02X}".format(byte) for byte in serial[:4])
                    print("UID:", uid_text)
                    if uid_text in AUTHORIZED_UIDS:
                        print("Card is authorized.")
                    else:
                        print("Card is not authorized.")
            else:
                print("Tag detected but UID could not be read; try one tag at a time.")
            time.sleep(1)
        else:
            time.sleep(0.1)

def test():
    print("Test traffic light (capteur)")
    counter = 0
    while counter < 3:
        TL_Jaune.value(0)
        TL_Rouge.value(0)
        TL_Vert.value(0)
        time.sleep(0.5)
        TL_Jaune.value(1)
        TL_Rouge.value(0)
        TL_Vert.value(0)
        time.sleep(0.5)
        TL_Jaune.value(0)
        TL_Rouge.value(1)
        TL_Vert.value(0)
        time.sleep(0.5)
        TL_Jaune.value(0)
        TL_Rouge.value(0)
        TL_Vert.value(1)
        time.sleep(0.5)
        counter += 1

    print("Test potentiomètre (sortie)")
    while counter < 6:
        valeur = potentiometre.read()
        print("Valeur du potentiomètre:", valeur)
        time.sleep(0.5)
        counter += 1

    print("Buzzer test (sortie)")
    while counter < 9:
        buzzer.value(1)
        time.sleep(0.5)
        buzzer.value(0)
        time.sleep(0.5)
        counter += 1

    print("Reed switch test (capteur)")
    while counter < 12:
        if reed_switch.value() == 1:
            print("Reed switch activated")
        else:
            print("Reed switch not activated")
        time.sleep(0.5)
        counter += 1

    print("Done testing all components.")

def display_message(message):
    oled.fill(0)  # Efface l'écran
    oled.text(message, 0, 0)  # Affiche le message à la position (0, 0)
    oled.show()  # Met à jour l'affichage

if __name__ == "__main__":
    # test()
    run()