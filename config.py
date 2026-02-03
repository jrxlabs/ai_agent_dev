# Serial connection settings
SERIAL_PORT = "/dev/ttyACM0"
BAUD_RATE = 9600
TIMEOUT = 2  # seconds

# Friendly name -> Arduino pin number
PIN_MAP = {
    "led_builtin": 13,
    "relay_1": 7,
    "relay_2": 8,
}
