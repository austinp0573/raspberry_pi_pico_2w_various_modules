from machine import UART, Pin
import time
import ld2410

uart = UART(0, baudrate=256000, tx=Pin(0), rx=Pin(1))

uart.enable_config()