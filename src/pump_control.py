import time

def pump_on():
    print("Pump ON")

def pump_off():
    print("Pump OFF")

def water_plants(duration=5):
    pump_on()
    time.sleep(duration)
    pump_off()