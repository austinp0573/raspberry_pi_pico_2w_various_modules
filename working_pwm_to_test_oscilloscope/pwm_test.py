from machine import Pin, PWM
from time import sleep

# Set up PWM Pin
led = machine.Pin(5)
led_pwm = PWM(led)
duty_step = 129  # Step size for changing the duty cycle

#Set PWM frequency
frequency = 200
led_pwm.freq (frequency)

while True:
    led_pwm.duty_u16(5000)
    