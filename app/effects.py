"""Fast, non-destructive RGB effects used by the live camera."""

from __future__ import annotations

import numpy as np

EFFECTS = ("normal", "rgb shift", "scanlines", "mirror", "posterize", "dither", "frame blend")


def apply(frame: np.ndarray, effect: str, amount: int, previous: np.ndarray | None = None) -> np.ndarray:
    """Return a processed RGB frame without mutating the camera buffer."""
    image = frame.copy()
    strength = max(0, min(100, amount))
    if effect == "rgb shift":
        shift = max(1, strength // 4)
        image[:, :, 0] = np.roll(image[:, :, 0], shift, axis=1)
        image[:, :, 2] = np.roll(image[:, :, 2], -shift, axis=0)
    elif effect == "scanlines":
        image[::max(2, 12 - strength // 10)] //= 2
    elif effect == "mirror":
        band = max(1, strength // 5)
        image[:, band::2] = image[:, : -band or None : -2]
    elif effect == "posterize":
        levels = max(2, 16 - strength // 9)
        step = max(1, 256 // levels)
        image = (image // step) * step
    elif effect == "dither":
        pattern = np.array([[0, 8], [12, 4]], dtype=np.uint16) * max(1, strength // 8)
        threshold = np.tile(pattern, (image.shape[0] // 2 + 1, image.shape[1] // 2 + 1))[: image.shape[0], : image.shape[1]]
        image = np.where(image > threshold[:, :, None], 255, 0).astype(np.uint8)
    elif effect == "frame blend" and previous is not None and previous.shape == image.shape:
        alpha = strength / 100
        image = (image * (1 - alpha) + previous * alpha).astype(np.uint8)
    return image
