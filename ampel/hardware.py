import sys

from . import display, driver
from .signal import DIRECTIONS

LAMP_SPEED_HZ = 2400000
DISPLAY_SPEED_HZ = 24000000


def open_strip(settings):
    lamps = settings["lamps"]
    return driver.Strip(
        driver.Spi(lamps["spi"], LAMP_SPEED_HZ),
        len(DIRECTIONS), lamps["brightness"], lamps["pixels"],
    )


def open_screen(settings, lines):
    shown = settings["display"]
    bus = None
    dc = None
    try:
        bus = driver.Spi(shown["spi"], DISPLAY_SPEED_HZ)
        dc = lines.output(shown["dc"])
        panel = driver.Tft(bus, dc)
    except Exception as error:
        if bus:
            bus.close()
        if dc:
            lines.release(dc)
        print(f"Anzeige nicht verfuegbar, Steuerung laeuft ohne: {error}", file=sys.stderr)
        return None, None
    return display.Screen(panel), panel
