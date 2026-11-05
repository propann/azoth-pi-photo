"""Driver for the M5Stack CardKB I2C keyboard."""

from __future__ import annotations

try:
    from smbus2 import SMBus
except ImportError:  # Raspberry Pi OS package python3-smbus
    from smbus import SMBus


class CardKB:
    def __init__(self, bus_number: int, address: int) -> None:
        self.address = address
        self.bus = SMBus(bus_number)

    def read_key(self) -> str | None:
        """Return one key, or None when the keyboard has no pending key."""
        try:
            code = self.bus.read_byte(self.address)
        except OSError:
            return None
        return chr(code) if code else None

    def close(self) -> None:
        self.bus.close()
