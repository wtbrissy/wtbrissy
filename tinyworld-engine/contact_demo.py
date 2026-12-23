"""Standalone 2D illustration of a hidden wheel/rail overlap. Python 3.8+.

This educational example uses arbitrary dimensions in millimetres. It has no
dependency on the TinyWorld renderer, assets, internal tests or input formats.
"""

from math import sqrt

TREAD_RADIUS = 100
FLANGE_RADIUS = 116  # In front of the tread, closer to the camera.
HALF_WIDTH = 18      # Half-width of a raised section centred below the axle.
BASE_Y = TREAD_RADIUS


def rail_top(x, rise):
    return BASE_Y - rise if abs(x) <= HALF_WIDTH else BASE_Y


def camera_frame(rise, mask_radius=FLANGE_RADIUS):
    """Return a flat side view, sampled at 1 mm per pixel, with y increasing down."""
    pixels = bytearray()
    for y in range(-130, 155):
        for x in range(-175, 175):
            rail_y = rail_top(x, rise)
            if x * x + y * y <= mask_radius ** 2:
                pixels.append(2)  # Opaque foreground wheel flange.
            elif rail_y <= y < BASE_Y + 24:
                pixels.append(1)  # Rail or raised section.
            else:
                pixels.append(0)
    return pixels


def overlap_mm(rise):
    """Sample the tread section behind the flange at the same 1 mm spacing."""
    deepest = 0.0
    for x in range(-TREAD_RADIUS, TREAD_RADIUS + 1):
        tread_bottom = sqrt(TREAD_RADIUS ** 2 - x ** 2)
        deepest = max(deepest, tread_bottom - rail_top(x, rise))
    return deepest


def main():
    reference = camera_frame(0)
    for rise in (0, 30, 60):
        frame = camera_frame(rise)
        changed = sum(a != b for a, b in zip(reference, frame))
        print(f"Changed pixels: {changed} | Tread overlap: {overlap_mm(rise):g} mm")
        assert changed == 0
        assert overlap_mm(rise) == rise

    # Control case. Removing the flange exposes the outer edges of the step.
    assert camera_frame(0, TREAD_RADIUS) != camera_frame(60, TREAD_RADIUS)


if __name__ == "__main__":
    main()
