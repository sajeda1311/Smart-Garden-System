from sensor import read_soil_moisture
from pump_control import water_plants
from config import MOISTURE_THRESHOLD

def monitor():
    moisture = read_soil_moisture()
    print(f"Moisture Level: {moisture}")

    if moisture < MOISTURE_THRESHOLD:
        print("Soil is dry. Watering plants...")
        water_plants()
    else:
        print("Soil moisture is sufficient.")

if __name__ == "__main__":
    while True:
        monitor()