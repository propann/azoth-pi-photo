"""Safe Raspberry Pi status and display-control helpers."""

from __future__ import annotations

import shutil
import socket
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class SystemStatus:
    temperature_c: float | None
    storage_free_gb: float
    ip_address: str | None
    brightness_percent: int | None


def _temperature() -> float | None:
    try:
        return int(Path("/sys/class/thermal/thermal_zone0/temp").read_text().strip()) / 1000
    except (FileNotFoundError, ValueError, PermissionError):
        return None


def _ip_address() -> str | None:
    try:
        ip = socket.gethostbyname(socket.gethostname())
        return None if ip.startswith("127.") else ip
    except OSError:
        return None


def _backlight() -> tuple[Path, int] | None:
    for maximum in Path("/sys/class/backlight").glob("*/max_brightness"):
        try:
            return maximum.parent / "brightness", int(maximum.read_text().strip())
        except (OSError, ValueError):
            continue
    return None


def brightness_percent() -> int | None:
    device = _backlight()
    if device is None:
        return None
    path, maximum = device
    try:
        return round(int(path.read_text().strip()) * 100 / maximum)
    except (OSError, ValueError):
        return None


def set_brightness(percent: int) -> bool:
    device = _backlight()
    if device is None:
        return False
    path, maximum = device
    value = max(1, min(maximum, round(maximum * max(1, min(100, percent)) / 100)))
    try:
        path.write_text(str(value))
        return True
    except OSError:
        return False


def status() -> SystemStatus:
    free = shutil.disk_usage("/").free / (1024**3)
    return SystemStatus(_temperature(), free, _ip_address(), brightness_percent())
