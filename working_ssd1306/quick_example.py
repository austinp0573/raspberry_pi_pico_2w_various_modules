# Import Library
from ssd1306 import SSD1306_I2C
from machine import Pin,SoftI2C
from time import sleep

# Pin Setup
i2c = SoftI2C(scl=Pin(5), sda=Pin(4))
oled = SSD1306_I2C(128, 64, i2c)

while True: 
    # Text Display (Text,x,y,color)
    oled.text("<line one text>",0,0,1)
    oled.show()
    sleep(1)
    oled.fill(0)
    oled.text("<line two text>",0, 10, 1)
    oled.show()
    sleep(1)
    oled.fill(0)
    oled.text("<line three text>", 0, 20, 1)
    oled.show()
    sleep(1)
    oled.fill(0)
    oled.text("<line four text>", 0, 30, 1)
    oled.show()
    sleep(1)
    oled.fill(0)
    oled.text("<line five text>", 0, 40, 1)
    oled.show()
    sleep(1)
    oled.fill(0)
    oled.text("<line six text>", 0, 50, 1)
    oled.show()
    sleep(1)
    oled.fill(0)
