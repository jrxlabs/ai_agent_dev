#!/usr/bin/env python3
"""Interactive CLI for Arduino actuator control."""

import sys
import os

# Allow running as `python src/main.py` from the project root.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import config
from src.serial_comm import ArduinoConnection
from src.commands import set_pin, set_device


def print_help():
    print("\nCommands:")
    print("  list                  - List available devices")
    print("  on  <device|pin>      - Turn a device or pin ON")
    print("  off <device|pin>      - Turn a device or pin OFF")
    print("  raw <message>         - Send a raw string to the Arduino")
    print("  help                  - Show this help message")
    print("  quit                  - Exit\n")


def handle_command(conn: ArduinoConnection, parts: list[str]):
    cmd = parts[0].lower()

    if cmd == "list":
        print("Configured devices:")
        for name, pin in config.PIN_MAP.items():
            print(f"  {name:20s} -> pin {pin}")

    elif cmd in ("on", "off"):
        if len(parts) < 2:
            print("Usage: on/off <device_name|pin_number>")
            return
        target = parts[1]
        state = cmd == "on"

        # Try as device name first, then as raw pin number.
        if target in config.PIN_MAP:
            resp = set_device(conn, target, state)
        elif target.isdigit():
            resp = set_pin(conn, int(target), state)
        else:
            print(f"Unknown target '{target}'. Use 'list' to see devices.")
            return
        print(f"Arduino: {resp}")

    elif cmd == "raw":
        if len(parts) < 2:
            print("Usage: raw <message>")
            return
        resp = conn.send(" ".join(parts[1:]))
        print(f"Arduino: {resp}")

    elif cmd == "help":
        print_help()

    else:
        print(f"Unknown command '{cmd}'. Type 'help' for usage.")


def main():
    # Try auto-detection, fall back to config default.
    port = ArduinoConnection.detect_port() or config.SERIAL_PORT
    print(f"Connecting to Arduino on {port} ...")

    conn = ArduinoConnection(port=port)
    try:
        conn.open()
    except Exception as e:
        print(f"Failed to open serial port: {e}")
        sys.exit(1)

    print("Connected. Type 'help' for commands.\n")

    try:
        while True:
            try:
                line = input(">> ").strip()
            except EOFError:
                break
            if not line:
                continue
            parts = line.split()
            if parts[0].lower() in ("quit", "exit"):
                break
            try:
                handle_command(conn, parts)
            except Exception as e:
                print(f"Error: {e}")
    except KeyboardInterrupt:
        print()
    finally:
        conn.close()
        print("Disconnected.")


if __name__ == "__main__":
    main()
