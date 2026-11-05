#!/usr/bin/env python3
"""Fullscreen glitch camera for the Azoth Pi Photo."""

from __future__ import annotations

import os
import time
from datetime import datetime
from pathlib import Path

import numpy as np
import pygame
from PIL import Image

from app.cardkb import CardKB
from app.config import HARDWARE
from app.rotary import RotaryInput

EFFECTS = ("normal", "rgb shift", "scanlines", "mirror", "posterize")


class CameraSource:
    def __init__(self) -> None:
        self.camera = None
        try:
            from picamera2 import Picamera2

            self.camera = Picamera2()
            config = self.camera.create_preview_configuration(
                main={"size": (800, 480), "format": "RGB888"}
            )
            self.camera.configure(config)
            self.camera.start()
            time.sleep(1)
        except (ImportError, RuntimeError, OSError):
            self.camera = None

    def frame(self) -> np.ndarray:
        if self.camera is not None:
            # Camera is landscape; rotate it to match the 480x800 DSI panel.
            return np.rot90(self.camera.capture_array("main"), k=1)
        # Development fallback: visible test pattern when no CSI camera exists.
        y, x = np.indices((HARDWARE.height, HARDWARE.width))
        return np.dstack(((x + int(time.time() * 20)) % 255, y % 255, (x + y) % 255)).astype(np.uint8)

    def close(self) -> None:
        if self.camera is not None:
            self.camera.stop()
            self.camera.close()


def apply_effect(frame: np.ndarray, effect: str, amount: int) -> np.ndarray:
    image = frame.copy()
    if effect == "rgb shift":
        image[:, :, 0] = np.roll(image[:, :, 0], amount, axis=1)
        image[:, :, 2] = np.roll(image[:, :, 2], -amount, axis=0)
    elif effect == "scanlines":
        image[:: max(2, 10 - amount // 12)] //= 2
    elif effect == "mirror":
        image[:, amount::2] = image[:, : -amount or None : -2]
    elif effect == "posterize":
        levels = max(2, 16 - amount // 10)
        image = (image // (256 // levels)) * (256 // levels)
    return image


class GlitchCam:
    def __init__(self) -> None:
        os.environ.setdefault("SDL_VIDEODRIVER", "kmsdrm")
        pygame.init()
        self.screen = pygame.display.set_mode((HARDWARE.width, HARDWARE.height), pygame.FULLSCREEN)
        pygame.mouse.set_visible(False)
        self.font = pygame.font.Font(None, 28)
        self.camera = CameraSource()
        self.rotary = RotaryInput(HARDWARE.encoder_a, HARDWARE.encoder_b, HARDWARE.encoder_button)
        try:
            self.keyboard = CardKB(HARDWARE.cardkb_bus, HARDWARE.cardkb_address)
        except OSError:
            self.keyboard = None
        self.effect_index = 0
        self.amount = 24
        self.running = True
        self.last_frame: np.ndarray | None = None
        self.status = "PRET"
        Path(HARDWARE.photos_dir).mkdir(parents=True, exist_ok=True)

    @property
    def effect(self) -> str:
        return EFFECTS[self.effect_index]

    def handle(self, action: str) -> None:
        if action in ("right", "]"):
            self.effect_index = (self.effect_index + 1) % len(EFFECTS)
        elif action in ("left", "["):
            self.effect_index = (self.effect_index - 1) % len(EFFECTS)
        elif action in ("+", "="):
            self.amount = min(100, self.amount + 4)
        elif action == "-":
            self.amount = max(0, self.amount - 4)
        elif action in ("capture", " ", "\r", "\n"):
            self.capture()
        elif action.lower() == "q":
            self.running = False

    def capture(self) -> None:
        if self.last_frame is None:
            return
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        path = Path(HARDWARE.photos_dir) / f"AZOTH-{stamp}-{self.effect.replace(' ', '-')}.jpg"
        Image.fromarray(self.last_frame).save(path, quality=95)
        self.status = f"SAUVE: {path.name}"

    def draw(self, frame: np.ndarray) -> None:
        surface = pygame.image.frombuffer(frame.tobytes(), frame.shape[1::-1], "RGB")
        self.screen.blit(surface, (0, 0))
        overlay = pygame.Surface((HARDWARE.width, 86), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        self.screen.blit(overlay, (0, HARDWARE.height - 86))
        label = self.font.render(f"{self.effect.upper()}  {self.amount:03d}", True, (255, 230, 80))
        hint = self.font.render("ENC: effet | APPUI: photo | Q: quitter", True, (255, 255, 255))
        self.screen.blit(label, (14, HARDWARE.height - 76))
        self.screen.blit(hint, (14, HARDWARE.height - 42))
        pygame.display.flip()

    def run(self) -> None:
        clock = pygame.time.Clock()
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    self.handle(event.unicode or chr(event.key))
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    self.capture()
            for action in self.rotary.poll():
                self.handle(action)
            if self.keyboard is not None:
                key = self.keyboard.read_key()
                if key:
                    self.handle(key)
            self.last_frame = apply_effect(self.camera.frame(), self.effect, self.amount)
            self.draw(self.last_frame)
            clock.tick(20)
        self.close()

    def close(self) -> None:
        if self.keyboard is not None:
            self.keyboard.close()
        self.rotary.close()
        self.camera.close()
        pygame.quit()


if __name__ == "__main__":
    GlitchCam().run()
