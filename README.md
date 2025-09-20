# Pyranometer Data Logger

A Python-based data logging system for measuring solar irradiance using a pyranometer sensor connected to a Raspberry Pi via an ADS1115 ADC.

## Overview

This project continuously monitors solar irradiance measurements from a pyranometer sensor and logs the data to CSV files. The system reads voltage measurements from the sensor through an ADS1115 analog-to-digital converter and converts them to irradiance values in W/m².

## Features

- **Continuous Data Logging**: Automatically logs measurements every 30 seconds
- **Daily File Organization**: Creates separate CSV files for each day
- **High-Precision Measurements**: Uses differential measurement (A0-A1) for improved accuracy
- **Calibrated Output**: Converts raw voltage to irradiance using sensor-specific sensitivity
- **Automatic Headers**: Adds CSV headers to new files automatically

## Hardware Requirements

- Raspberry Pi (any model with I2C support)
- ADS1115 16-bit ADC
- Pyranometer sensor with known sensitivity specification
- Appropriate wiring connections

## Software Dependencies

Install the required Python packages:

```bash
pip install adafruit-circuitpython-ads1x15
pip install adafruit-blinka
```

## Wiring

Connect the components as follows:

- **ADS1115 to Raspberry Pi:**
  - VDD → 3.3V
  - GND → Ground
  - SCL → GPIO 3 (SCL)
  - SDA → GPIO 2 (SDA)

- **Pyranometer to ADS1115:**
  - Positive terminal → A0
  - Negative terminal → A1

## Configuration

Before running the script, update the calibration factor in `pyranometer_reading.py`:

```python
sensitivity = 25.57e-6  # volts per W/m² - update with your sensor's certificate value
```

This value should match your specific pyranometer's sensitivity as specified in its calibration certificate.

## Usage

1. Ensure I2C is enabled on your Raspberry Pi
2. Connect the hardware as described above
3. Run the logging script:

```bash
python pyranometer_reading.py
```

4. Stop logging with `Ctrl+C`

## Data Output

The system creates CSV files in the `data/` directory with the following format:

- **Filename**: `pyranometer_YYYY-MM-DD.csv`
- **Columns**:
  - `Timestamp`: ISO format timestamp
  - `Voltage (V)`: Raw voltage measurement (6 decimal places)
  - `Irradiance (W/m²)`: Calculated irradiance (2 decimal places)

### Example Output

```csv
Timestamp,Voltage (V),Irradiance (W/m²)
2025-09-20T16:47:00,0.000031,3.12
2025-09-20T16:47:30,0.000516,51.56
2025-09-20T16:48:00,0.000500,50.00
```

## Technical Details

- **ADC Configuration**: ADS1115 with gain=16 (±0.256V range)
- **Measurement Method**: Differential measurement (A0-A1)
- **Sampling Rate**: 30-second intervals
- **Precision**: 16-bit ADC resolution
- **Data Format**: CSV with ISO timestamp

## File Structure

```
pyranometer/
├── pyranometer_reading.py    # Main logging script
├── data/                     # Data output directory
│   └── pyranometer_YYYY-MM-DD.csv
└── README.md                 # This file
```

## Troubleshooting

### Common Issues

1. **I2C Communication Errors**
   - Verify I2C is enabled: `sudo raspi-config` → Interface Options → I2C
   - Check wiring connections
   - Verify ADS1115 address: `sudo i2cdetect -y 1`

2. **Permission Errors**
   - Ensure user is in the `i2c` group: `sudo usermod -a -G i2c $USER`
   - Reboot after adding to group

3. **Negative Irradiance Values**
   - Check sensor polarity (swap A0 and A1 connections if needed)
   - Verify sensitivity value is correct

## License

This project is open source. Please ensure compliance with any sensor manufacturer specifications and local regulations for weather monitoring equipment.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this project.