import machine, PWM
import time
from Pins import Pins
from machine import ADC, SoftSPI, SoftI2C

from mfrc522 import MFRC522
import ssd1306

i2c = SoftI2C(sda=Pins.A1, scl=Pins.A2)

oled = ssd1306.SSD1306_I2C(128, 32, i2c)


# ========= [Assignation de variable] =========

# Servo
servo =  machine.Pin(Pins.D2, machine.Pin.OUT)
servo_pwm = machine.PWM(servo)
servo_pwm.freq(50)
MIN= 25 
MAX = 77

# Buzzer
buzzer =  machine.Pin(Pins.D6, machine.Pin.OUT)
# .value(0 ou 1) pour utiliser

# Reed Switch
reed_switch =  machine.Pin(Pins.D7, machine.Pin.IN)

# Traffic Light
TL_Vert =  machine.Pin(Pins.D3, machine.Pin.OUT)
TL_Jaune =  machine.Pin(Pins.D4, machine.Pin.OUT)
TL_Rouge =  machine.Pin(Pins.D5, machine.Pin.OUT)


# Potentiomètre
potentiometre = ADC(Pins.A0)
potentiometre.atten(ADC.ATTN_11DB)

AUTHORIZED_UIDS = {"F3 A2 9D 13"}


def run():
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
        buzzer.value(0)
        
        display_message("Verouiller")
        traffic_light("eteint")

        status, _ = reader.request(reader.REQALL)
        if status == reader.OK:
            status, serial = reader.anticoll()
            if status == reader.OK:
                if serial[0] == 0x88:
                    display_message("Tag invalide, réessayez")
                else:
                    if badge_scanner(serial):
                        traffic_light("vert")
                        buzzer_beep(1)
                        display_message("Déverrouillage...")
                        traffic_light("eteint")
                        time.sleep(1)
                        # [Déverrouillage du coffre-fort (servo) + Reed Switch]
                        deverrouiller_servo()
                        display_message("Déverouillé")
                        while reed_switch.value() == 0:
                            time.sleep(0.1)

                        traffic_light("jaune")
                        delai = potentiometre_timer() * 1000
                        actual_time = time.ticks_ms()

                        while time.ticks_diff(time.ticks_ms(), actual_time) < delai and reed_switch.value() == 1:
                            display_message("Coffre ouvert")

                        display_message("Fermez le coffre")

                        while reed_switch.value() == 1:
                            buzzer_beep(1)

                        traffic_light("eteint")
                        display_message("Verouillage...")
                        # [Verrouillage du coffre-fort (servo)]
                        verrouiller_servo()
                        display_message("Verouiller")

                    else:
                        display_message("Accès refusé")
                        buzzer_beep(3)
                        traffic_light("rouge")
                        time.sleep(1)
                        traffic_light("eteint")
            else:
                display_message("Tag détecté mais lecture échouée")
                buzzer_beep(5)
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

    print("Test servo moteur")
    deverrouiller_servo()
    time.sleep(2)

    verrouiller_servo()
    time.sleep(2)

    

def display_message(message):
    oled.fill(0)  # Efface l'écran
    oled.text(message, 0, 0)  # Affiche le message à la position (0, 0)
    oled.show()  # Met à jour l'affichage

def traffic_light(color):
    TL_Vert.value(0)
    TL_Jaune.value(0)
    TL_Rouge.value(0)

    if color == "vert":
        TL_Vert.value(1)
    elif color == "jaune":
        TL_Jaune.value(1)
    elif color == "rouge":
        TL_Rouge.value(1)

def potentiometre_timer():
    valeur = potentiometre.read()
    delai = valeur * 60 / 4095
    return delai

def buzzer_beep(duration):
    while duration > 0:
        buzzer.value(1)
        time.sleep(0.1)
        buzzer.value(0)
        time.sleep(0.1)
        duration -= 1

def deverrouiller_servo():
    cycle = MIN
    while cycle < MAX:
        cycle += 1
        servo_pwm.duty(cycle)
        time.sleep(0.05)

def verrouiller_servo():
    cycle = MAX 
    while cycle > MIN:
        cycle -= 1
        servo_pwm.duty(cycle)
        time.sleep(0.05)

def badge_scanner(serial):
    if serial[0] == 0x88:
        return False

    uid_text = " ".join("{:02X}".format(byte) for byte in serial[:4])
    return uid_text in AUTHORIZED_UIDS

if __name__ == "__main__":
    # test()
    run()
