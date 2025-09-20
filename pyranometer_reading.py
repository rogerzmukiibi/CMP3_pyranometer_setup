import board
import busio
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn
import time
import csv
from datetime import datetime

# --- Setup I2C and ADC ---
i2c = busio.I2C(board.SCL, board.SDA)
ads = ADS.ADS1115(i2c)
ads.gain = 16  # ±0.256 V range for small voltages

# Differential channel A0 - A1
chan = AnalogIn(ads, ADS.P0, ADS.P1)

# --- Calibration factor (update with your sensor’s certificate value) ---
sensitivity = 25.57e-6  # volts per W/m²

def get_filename():
    today = datetime.now().strftime("%Y-%m-%d")
    return f"data/pyranometer_{today}.csv"

def write_header_if_new(filename):
    with open(filename, mode="a", newline="") as file:
        writer = csv.writer(file)
        if file.tell() == 0:  # empty file, write header
            writer.writerow(["Timestamp", "Voltage (V)", "Irradiance (W/m²)"])

print("Logging started. Press Ctrl+C to stop.")

try:
    while True:
        filename = get_filename()
        write_header_if_new(filename)

        volts = chan.voltage
        irradiance = volts / sensitivity
        timestamp = datetime.now().isoformat(timespec="seconds")

        with open(filename, mode="a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, f"{volts:.6f}", f"{irradiance:.2f}"])

        print(f"{timestamp} | {volts:.6f} V | {irradiance:.2f} W/m²")

        time.sleep(30)  # 30-second interval

except KeyboardInterrupt:
    print("\nLogging stopped.")
