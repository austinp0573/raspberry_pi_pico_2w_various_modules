import network
import socket
import time
import login
from machine import Pin, ADC, PWM

# set up onboard led, temp sensor and pin 16 as a PWM
led = Pin("LED", Pin.OUT)
temp_sensor = ADC(4)
pwm_pin = PWM(Pin(16))

state = "OFF"

# this function turns the temp sensor ADC value into degrees celcius
def read_temperature():
    conversion_factor = 3.3 / (65535)
    reading = temp_sensor.read_u16() * conversion_factor  
    temperature = 27 - (reading - 0.706) / 0.001721

    return temperature

# this function connects the pico to a wifi network
def connect():
    #Sets up wireless module instance, turn on the wireless hardware, and then connect with our credentials
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(login.ssid, login.pwd)
    # We print the status of the connection here to help see whats going on
    while wlan.isconnected() == False:
        print("Connecting, please wait...")
        time.sleep(1)
    # Once it completes the while true loop, we will print out the Pico's IP on the network
    print("Connected! ip = ", wlan.ifconfig()[0])

# you can call this function to make the pico host its own wifi AP instead
def ap_setup():
    # Sets up wireless module instance, configures access point, then turns on Wi-Fi hardware
    ap = network.WLAN(network.AP_IF)
    ap.config(ssid=ssid, password=password)
    ap.active(True)
    # We print the status of the connection here to help see whats going on
    while ap.active() == False:
        print("Initialising access point...")
        time.sleep(1)
        
    # Once it completes the while true loop, we will print out the Pico's IP on the network, will default to 192.168.4.1
    print("AP is operational, ip = ", ap.ifconfig()[0])

# function to open a socket which is what the pico uses to allow other devices to send and recieve information with.
def open_socket():
    # gets adress information for the socket, create a socket, bind it, then start listening for any clients trying to connect
    address = socket.getaddrinfo('0.0.0.0', 80)[0][-1]
    s = socket.socket()
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(address)
    s.listen(1)
    # then we will return this socket so we can use it in our main section
    return (s)

# This defines the webpage to be served.
def webpage(state, temperature):
    html = f"""
            <!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Light Control</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f0f4f7;
            color: #333;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }}

        h1 {{
            color: #4CAF50;
            font-size: 2em;
            margin-bottom: 20px;
        }}

        .container {{
            background-color: #ffffff;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
            width: 300px;
            text-align: center;
        }}

        .form-group {{
            margin-bottom: 15px;
        }}

        input[type="submit"] {{
            background-color: #4CAF50;
            color: white;
            border: none;
            padding: 10px 20px;
            font-size: 1.1em;
            border-radius: 5px;
            cursor: pointer;
            width: 100%;
        }}

        input[type="submit"]:hover {{
            background-color: #45a049;
        }}

        p {{
            font-size: 1.2em;
            color: #555;
        }}

        .status {{
            font-weight: bold;
            color: #4CAF50;
        }}

        .temperature {{
            font-weight: bold;
            color: #ff9800;
        }}
    </style>
</head>
<body>

    <div class="container">
        <h1>Smart Light Control</h1>

        <div class="form-group">
            <form action="./on">
                <input type="submit" value="Turn Light On" />
            </form>
        </div>

        <div class="form-group">
            <form action="./off">
                <input type="submit" value="Turn Light Off" />
            </form>
        </div>

        <p>LED state: <span class="status">{state}</span></p>
        <p>Temperature: <span class="temperature">{temperature}°C</span></p>
    </div>

</body>
</html>
            """
    # return the webpage as a string so we can serve it in our main section
    return str(html)

# start by either hosting ap or connecting to Wi-Fi
connect()
#ap_setup()
# and then open the socket
s = open_socket()

try:
    # this loop ensures the page is served everytime a client connects, not just once.
    while True:
        # this is a blocking call, the code will stop here until a client tries to connect
        client = s.accept()[0]
        # when a client does connect, it will send a request which we will store in a variable
        request = client.recv(1024)
        request = str(request)
        # here we assign path and request to a value incase the request cant be split
        path = "empty"
        parameters = "empty"
        
        # this tries extracts the request and splits it into its path and parameters
        try:
            request = request.split()[1]
            path, parameter = request.split("?")
            print(path, parameter)
        except:
            pass
        
        # here we use comparative logic to control the LED based on the PATH, not the request now
        if path == "/on":
            led.value(1)
            state = "ON"
        elif path == "/off":
            led.value(0)
            state = "OFF"

            
        # update the temperature to send to the webpage
        temperature = read_temperature()
        # then we recreate the html site with the updated states
        html = webpage(state,temperature)
        # This sends a http response header back to our client, some browsers might not work without this line. very technical.
        #client.send("HTTP/1.1 200 OK\r\nContent-type: text/html\r\n\r\n")
        client.send(html)
        # end by closing the client, will reopen again next loop.
        client.close()
    
# if we get an error, we will close the connection and let us know there was an error.
except OSError as e:
    client.close()
    print("Error: connection closed")