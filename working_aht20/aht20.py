from machine import I2C, Pin, UART
from ahtx0 import AHT20  # Assuming AHT20 is compatible with AHT21 and supported by ahtx0 library
import time
import ubinascii

# Initialize I2C interface (adjust pins and frequency as needed)
i2c = I2C(0, scl=Pin(5), sda=Pin(4), freq=100000)

# Initialize the AHT21 sensor
sensor_aht21 = AHT20(i2c)

while True:
    # Read temperature and humidity from AHT21
    temp_aht21 = sensor_aht21.temperature  # Apply offset
    rh_aht21 = sensor_aht21.relative_humidity
    temp_aht21_F = temp_aht21 * 1.8 + 32  # Convert to Fahrenheit

    print(f"Temperature (ENS160): {temp_aht21_F:.2f} °F")
    print(f"Humidity (ENS160): {rh_aht21:.2f} %")
    time.sleep(1)