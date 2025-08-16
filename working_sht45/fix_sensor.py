import time
from machine import Pin, I2C
import sht4x

i2c = I2C(0, sda=Pin(4), scl=Pin(5))  # Correct I2C pins for RP2040
sht = sht4x.SHT4X(i2c)

sht.heater_power = sht4x.HEATER110mW
sht.heat_time = sht4x.TEMP_1

while True:
    thing1 = time.localtime()
    thing2 = thing1[3]
    thing3 = thing1[4]
    print(thing2, ":", thing3)
    if thing2 <= 18 and thing3 <= 59:
        print("Current Heater power setting: ", sht.heater_power)
        print("Current Heater time setting: ", sht.heat_time)
        temperature, relative_humidity = sht.measurements
        tempf = temperature * (9/5) + 32
        print(f"Temperature: {tempf:.2f}°F")
        print(f"Relative Humidity: {relative_humidity:.2}%")
        print()
        time.sleep(0.5)
    #sht.heater_power = heater_power
    #shit.heat_time = 
        
        
 