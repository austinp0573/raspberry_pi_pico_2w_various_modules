# SPDX-FileCopyrightText: Copyright (c) 2023 Jose D. Montoya
#
# SPDX-License-Identifier: MIT

import time
from machine import Pin, I2C
import sht4x

i2c = I2C(0, sda=Pin(4), scl=Pin(5))  # Correct I2C pins for RP2040
sht = sht4x.SHT4X(i2c)

sht.temperature_precision = sht4x.HIGH_PRECISION

while True:
    for temperature_precision in sht4x.temperature_precision_values:
        print("Current Temperature precision setting: ", sht.temperature_precision)
        for _ in range(100):
            temperature, relative_humidity = sht.measurements
            tempF = temperature * (9/5) + 32
            print(f"Temperature: {tempF:.2f}°F")
            print(f"Relative Humidity: {relative_humidity:.2%}%")
            time.sleep(0.5)
        sht.temperature_precision = temperature_precision