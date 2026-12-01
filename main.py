import machine 
import time
from Pins import Pins
# Assignation de variable

# Capteur RFID
RFID_SDA = machine.Pin(Pins.D10)
RFID_SCK =  machine.Pin(Pins.D13)
RFID_MOSI =  machine.Pin(Pins.D11)
RFID_RST =  machine.Pin(Pins.D12)

# Servo
servo =  machine.Pin(Pins.D5)
servo_pwn =machine.PWM(servo)
servo_pwn.freq(50)

# Buzzer
buzzer =  machine.Pin(Pins.D6)

# Reed Switch
reed_switch =  machine.Pin(Pins.D7)

# Traffic Light
TL_Vert =  machine.Pin(Pins.D3)
TL_Jaune =  machine.Pin(Pins.D4)
TL_Rouge =  machine.Pin(Pins.D5)

# Écran
ecran_SDA =  machine.Pin(Pins.A4)
ecran_SCL =  machine.Pin(Pins.A5)

# Potentiomètre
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





