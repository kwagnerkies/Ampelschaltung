import tomllib

KEYS = {
    "lamps": ["spi", "brightness", "pixels"],
    "sensors": ["north", "east", "south", "west"],
    "switches": ["power", "fault"],
    "display": ["spi", "dc"],
    "api": ["socket"],
    "timing": ["yellow", "all_red", "red_yellow", "base_green", "max_green", "follow", "extension"],
}

SPI_PINS = {7: "spi0 ce1", 8: "spi0 ce0", 9: "spi0 miso", 10: "spi0 mosi", 11: "spi0 sclk",
            18: "spi1 ce0", 19: "spi1 miso", 20: "spi1 mosi", 21: "spi1 sclk"}


class ConfigError(Exception):
    pass


def load(path):
    try:
        with open(path, "rb") as handle:
            config = tomllib.load(handle)
    except FileNotFoundError:
        raise ConfigError(f"{path} nicht gefunden")
    except tomllib.TOMLDecodeError as error:
        raise ConfigError(f"{path}: {error}")
    for section in config:
        if section not in KEYS:
            raise ConfigError(f"unbekannter Abschnitt {section}")
    for section in KEYS:
        if section not in config:
            raise ConfigError(f"Abschnitt {section} fehlt")
        for key in config[section]:
            if key not in KEYS[section]:
                raise ConfigError(f"unbekannter Schluessel {section}.{key}")
        for key in KEYS[section]:
            if key not in config[section]:
                raise ConfigError(f"{section}.{key} fehlt")
    validate(config)
    return config


def is_integer(value):
    return type(value) is int


def is_number(value):
    return type(value) is int or type(value) is float


def claim(used, pin, name):
    if not is_integer(pin):
        raise ConfigError(f"{name}: {pin!r} ist keine Pinnummer")
    if pin < 0 or pin > 27:
        raise ConfigError(f"{name}: BCM {pin} liegt ausserhalb von 0 bis 27")
    if pin in used:
        raise ConfigError(f"BCM {pin} ist doppelt belegt: {used[pin]} und {name}")
    used[pin] = name


def validate(config):
    used = {}
    for name in config["sensors"]:
        claim(used, config["sensors"][name], f"sensors.{name}")
    for name in config["switches"]:
        claim(used, config["switches"][name], f"switches.{name}")
    for pin in SPI_PINS:
        claim(used, pin, SPI_PINS[pin])
    claim(used, config["display"]["dc"], "display.dc")

    pixels = config["lamps"]["pixels"]
    message = f"lamps.pixels {pixels}: drei Listen mit Pixeln von 0 bis 7, keiner doppelt"
    if type(pixels) is not list or len(pixels) != 3:
        raise ConfigError(message)
    seen = []
    for group in pixels:
        if type(group) is not list or len(group) == 0:
            raise ConfigError(message)
        for pixel in group:
            if not is_integer(pixel) or pixel < 0 or pixel > 7 or pixel in seen:
                raise ConfigError(message)
            seen.append(pixel)

    if config["display"]["spi"] == config["lamps"]["spi"]:
        raise ConfigError("display.spi und lamps.spi duerfen nicht dasselbe Geraet sein")

    brightness = config["lamps"]["brightness"]
    if not is_integer(brightness) or brightness < 0 or brightness > 255:
        raise ConfigError(f"lamps.brightness {brightness!r}: ganze Zahl von 0 bis 255")

    timing = config["timing"]
    for name in timing:
        if not is_number(timing[name]) or timing[name] <= 0:
            raise ConfigError(f"timing.{name} {timing[name]!r}: Zahl groesser 0")
    if timing["max_green"] < timing["base_green"]:
        raise ConfigError("timing.max_green ist kleiner als timing.base_green")
