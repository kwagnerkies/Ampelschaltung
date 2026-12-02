import copy
import os
import tempfile
import tomllib
import unittest

from ..config import ConfigError, load, validate

TEMPLATE = os.path.join(os.path.dirname(__file__), "..", "..", "config.toml")


def template():
    with open(TEMPLATE, "rb") as handle:
        return tomllib.load(handle)


def load_text(text):
    with tempfile.NamedTemporaryFile("w", suffix=".toml", delete=False) as handle:
        handle.write(text)
    try:
        return load(handle.name)
    finally:
        os.remove(handle.name)


class ConfigTest(unittest.TestCase):
    def test_template_is_valid(self):
        self.assertEqual(load(TEMPLATE)["lamps"]["pixels"], [[7, 6], [4, 3], [1, 0]])

    def test_pin_on_a_spi_line_is_refused(self):
        settings = template()
        settings["sensors"]["west"] = 8
        with self.assertRaises(ConfigError):
            validate(settings)

    def test_duplicate_pin_is_refused(self):
        settings = template()
        settings["switches"]["fault"] = 23
        with self.assertRaises(ConfigError):
            validate(settings)

    def test_unknown_key_is_refused(self):
        with open(TEMPLATE) as handle:
            text = handle.read()
        with self.assertRaises(ConfigError):
            load_text(text.replace("north = 23", "north = 23\nnort = 5"))

    def test_missing_key_is_refused(self):
        with open(TEMPLATE) as handle:
            text = handle.read()
        with self.assertRaises(ConfigError):
            load_text(text.replace("brightness = 60\n", ""))

    def test_missing_section_is_refused(self):
        with self.assertRaises(ConfigError):
            load_text("[sensors]\nnorth = 23\n")

    def test_missing_file_is_refused(self):
        with self.assertRaises(ConfigError):
            load("/nicht/vorhanden/config.toml")

    def test_display_on_the_spi_device_of_the_lamps_is_refused(self):
        settings = template()
        settings["display"]["spi"] = settings["lamps"]["spi"]
        with self.assertRaises(ConfigError):
            validate(settings)

    def test_out_of_range_values_are_refused(self):
        base = template()
        for section, key, value in (("lamps", "brightness", 300), ("timing", "yellow", 0),
                                    ("sensors", "north", "23"),
                                    ("lamps", "pixels", [[0], [4, 0], [7]]),
                                    ("lamps", "pixels", [[0], [], [7]]),
                                    ("lamps", "pixels", [0, 4, 7]),
                                    ("timing", "yellow", True)):
            settings = copy.deepcopy(base)
            settings[section][key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ConfigError):
                validate(settings)
