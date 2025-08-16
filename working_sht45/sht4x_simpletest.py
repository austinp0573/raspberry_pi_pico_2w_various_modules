import time
from machine import Pin, I2C
import sht4x

i2c = I2C(0, sda=Pin(4), scl=Pin(5))  # Correct I2C pins for RP2040
sht = sht4x.SHT4X(i2c)

while True:
    temperature, relative_humidity = sht.measurements
    tempF = temperature * (9/5) + 32
    print(f"Temperature: {tempF: .2%}°F")
    print(f"Relative Humidity: {relative_humidity:.2%}%")
    print("")
    time.sleep(0.5)