"""Capture profiles that remain practical on a Raspberry Pi 3."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CaptureProfile:
    name: str
    fps: int
    quality: int
    description: str


PROFILES = (
    CaptureProfile("instant", 20, 88, "Reactivite maximale"),
    CaptureProfile("detail", 12, 95, "JPEG haute qualite"),
    CaptureProfile("lofi", 20, 72, "Fichiers legers et look brut"),
)
