import config
from src.serial_comm import ArduinoConnection


def set_pin(connection: ArduinoConnection, pin: int, state: bool) -> str:
    """Send a PIN command and return the Arduino's response."""
    state_str = "ON" if state else "OFF"
    return connection.send(f"PIN:{pin}:{state_str}")


def set_device(connection: ArduinoConnection, device_name: str, state: bool) -> str:
    """Look up a friendly device name and set its pin state."""
    pin = config.PIN_MAP.get(device_name)
    if pin is None:
        raise ValueError(
            f"Unknown device '{device_name}'. "
            f"Available: {', '.join(config.PIN_MAP)}"
        )
    return set_pin(connection, pin, state)
