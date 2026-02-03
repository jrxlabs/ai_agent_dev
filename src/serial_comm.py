import serial
import serial.tools.list_ports

import config


class ArduinoConnection:
    def __init__(self, port=None, baud_rate=None, timeout=None):
        self.port = port or config.SERIAL_PORT
        self.baud_rate = baud_rate or config.BAUD_RATE
        self.timeout = timeout or config.TIMEOUT
        self._conn = None

    # ------------------------------------------------------------------
    # Connection lifecycle
    # ------------------------------------------------------------------

    def open(self):
        """Open the serial connection to the Arduino."""
        self._conn = serial.Serial(
            port=self.port,
            baudrate=self.baud_rate,
            timeout=self.timeout,
        )
        # Wait for the Arduino to reset after opening the port
        import time
        time.sleep(2)

    def close(self):
        """Close the serial connection."""
        if self._conn and self._conn.is_open:
            self._conn.close()
        self._conn = None

    @property
    def is_open(self):
        return self._conn is not None and self._conn.is_open

    # ------------------------------------------------------------------
    # Communication
    # ------------------------------------------------------------------

    def send(self, message: str) -> str:
        """Send a text command and return the response line.

        The trailing newline is added automatically.
        """
        if not self.is_open:
            raise RuntimeError("Connection is not open")
        self._conn.write((message + "\n").encode("utf-8"))
        response = self._conn.readline().decode("utf-8").strip()
        return response

    # ------------------------------------------------------------------
    # Port auto-detection
    # ------------------------------------------------------------------

    @staticmethod
    def detect_port() -> str | None:
        """Return the first serial port that looks like an Arduino, or None."""
        for port_info in serial.tools.list_ports.comports():
            desc = (port_info.description or "").lower()
            if "arduino" in desc or "acm" in port_info.device.lower():
                return port_info.device
        return None
