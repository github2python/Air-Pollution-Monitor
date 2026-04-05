import network
import time
import machine
import socket

# --- SYSTEM CONFIGURATION ---
SSID = 'Wokwi-GUEST'   # Wokwi Virtual WiFi Gateway
PASSWORD = ''          
THINGSPEAK_API_KEY = '' # Replace before running!
HOST = "api.thingspeak.com"
# ----------------------------

# Initialize ADC on Pin 34 to read the Potentiometer (Simulated MQ-135)
adc = machine.ADC(machine.Pin(34))
adc.atten(machine.ADC.ATTN_11DB) # Allow reading full 0-3.3V range

def connect_wifi():
    print("Initializing Network Interface...")
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    wlan.connect(SSID, PASSWORD)
    while not wlan.isconnected():
        time.sleep(0.5)
        print(".", end="")
    print("\n[SUCCESS] Connected to WiFi!")
    print("IP Address:", wlan.ifconfig()[0])

def send_to_cloud(value):
    try:
        print(f"Transmitting Payload -> PPM: {value}")
        addr = socket.getaddrinfo(HOST, 80)[0][-1]
        s = socket.socket()
        s.connect(addr)
        
        # Format REST API HTTP GET Request
        path = "/update?api_key=" + THINGSPEAK_API_KEY + "&field1=" + str(value)
        request = bytes('GET %s HTTP/1.0\r\nHost: %s\r\n\r\n' % (path, HOST), 'utf8')
        
        s.send(request)
        s.close()
        print("[SUCCESS] Data logged to ThingSpeak backend.\n")
    except Exception as e:
        print("[ERROR] Network Exception:", e)

def main():
    print("=== IoT Air Quality SITL Engine Started ===")
    connect_wifi()
    
    while True:
        # Read raw ADC value (0 to 4095)
        raw_val = adc.read() 
        print("DEBUG - Raw ADC Voltage integer:", raw_val)
        
        if raw_val == 0:
            print("[WARNING] Sensor reading 0. Adjust simulated hardware slider.")
        
        # Calibration: Map 12-bit ADC value to a 0-1000 PPM scale
        simulated_ppm = int((raw_val / 4095.0) * 1000)
        
        # Transmit payload
        send_to_cloud(simulated_ppm)
        
        # API Rate Limit Delay
        print("Awaiting 15s API rate limit buffer...\n")
        time.sleep(15) 

if __name__ == "__main__":
    main()