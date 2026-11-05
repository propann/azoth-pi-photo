"""GPIO input adapter for a mechanical rotary encoder."""

from __future__ import annotations

from queue import SimpleQueue


class RotaryInput:
    def __init__(self, pin_a: int, pin_b: int, pin_button: int) -> None:
        self.events: SimpleQueue[str] = SimpleQueue()
        self._encoder = None
        try:
            from gpiozero import RotaryEncoder

            self._encoder = RotaryEncoder(pin_a, pin_b, max_steps=0, wrap=True)
            self._encoder.when_rotated_clockwise = lambda: self.events.put("right")
            self._encoder.when_rotated_counter_clockwise = lambda: self.events.put("left")
            self._encoder.when_pressed = lambda: self.events.put("capture")
            self._encoder.when_held = lambda: self.events.put("menu")
            self._encoder.hold_time = 1.0
        except (ImportError, OSError):
            # Allows development on a desktop without GPIO.
            self._encoder = None

    def poll(self) -> list[str]:
        events: list[str] = []
        while not self.events.empty():
            events.append(self.events.get())
        return events

    def close(self) -> None:
        if self._encoder is not None:
            self._encoder.close()
