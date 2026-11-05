from dataclasses import dataclass


@dataclass(frozen=True)
class HardwareConfig:
    width: int = 480
    height: int = 800
    cardkb_bus: int = 1
    cardkb_address: int = 0x5F
    encoder_a: int = 17
    encoder_b: int = 27
    encoder_button: int = 22
    photos_dir: str = "/home/pi/Pictures/AzothPiPhoto"


HARDWARE = HardwareConfig()
