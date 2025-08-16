from machine import I2C, Pin
import scd4x
from time import sleep

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100000)
scd = scd4x.SCD4X(i2c)
#scd.start_periodic_measurement()
scd.self_test()

while True:
    temperature = scd.temperature
    relative_humidity = scd.relative_humidity
    co2_ppm_level = scd.CO2
    if scd.data_ready:
        print()
        print(temperature)
        print(relative_humidity)
        print(co2_ppm_level)
    
    

