import time
from machine import Pin, I2C
import bmi160

i2c = I2C(0, sda=Pin(4), scl=Pin(5))  # Correct I2C pins for RP2040
bmi = bmi160.BMI160(i2c)

while True:
    gyrox, gyroy, gyroz = bmi.gyro
    print(f"x:{gyrox:.2f}°/s, y:{gyroy:.2f}°/s, z{gyroz:.2f}°/s")
    time.sleep(0.5)