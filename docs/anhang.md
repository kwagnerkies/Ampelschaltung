# Anhang

## Anhang 1: Konfliktprüfung

Jede Richtung hat eine Liste der Richtungen, die sie kreuzt. Vor jeder Ausgabe an die Lampen
läuft `check`. Zeigen zwei kreuzende Richtungen gleichzeitig eine Freigabe, gibt es einen
Fehler und die Anlage geht in den Notzustand (`ampel/signal.py`).

Listing 1: Konfliktmatrix und Prüfung (ampel/signal.py)

```python
CONFLICTS = {
    NORTH: [EAST, WEST],
    EAST: [NORTH, SOUTH],
    SOUTH: [EAST, WEST],
    WEST: [NORTH, SOUTH],
}

def check(aspects):
    for direction in DIRECTIONS:
        own = aspects[direction]
        if not own.is_releasing():
            continue
        for other in DIRECTIONS:
            if other in CONFLICTS[direction] and aspects[other].is_releasing():
                raise ConflictError(...)
```

## Anhang 2: Signalfolge

In der Tabelle steht, welches Signalbild auf welches folgen darf (`ampel/signal.py`). Am
Anfang fehlte Rot-Gelb, deshalb sprang die Ampel von Rot direkt auf Grün (KW 45).

Listing 2: Signalfolge vorher, ohne Rot-Gelb

```python
SUCCESSORS = {
    Aspect.RED: [Aspect.GREEN],
    Aspect.GREEN: [Aspect.YELLOW],
    Aspect.YELLOW: [Aspect.RED],
}
```

Listing 3: Signalfolge nachher (ampel/signal.py)

```python
SUCCESSORS = {
    Aspect.RED: [Aspect.RED_YELLOW],
    Aspect.RED_YELLOW: [Aspect.GREEN, Aspect.RED],
    Aspect.GREEN: [Aspect.YELLOW],
    Aspect.YELLOW: [Aspect.RED],
    Aspect.OFF: [Aspect.RED],
    Aspect.YELLOW_FLASH: [Aspect.RED],
}
```

## Anhang 3: Verlängerung der Grünzeit

Die Grünzeit ist die Grundgrünzeit plus 3 s je dicht folgendem Auto, höchstens 20 s
(`ampel/rule.py`). Mit den Werten aus der `config.toml` sind das `min(5 + 3 * following, 20)`
Sekunden.

Listing 4: Berechnung der Grünzeit (ampel/rule.py)

```python
def target(self, following):
    return min(self.base + self.step * following, self.maximum)
```

Dicht folgend heißt: höchstens 2 s nach dem vorigen Auto über dieselbe Haltelinie
(`ampel/control.py`).

Listing 5: Erkennen dicht folgender Autos (ampel/control.py)

```python
last = self.last_crossing[direction]
if last is not None and now - last <= self.follow:
    self.following += 1
self.last_crossing[direction] = now
```

## Anhang 4: Hall-Sensor

Der Hall-Sensor schaltet, solange der Magnet im Auto über ihm steht. Zuerst haben wir schon
beim Schließen gezählt, dadurch war ein Auto, das an Rot wartet, schon eine Durchfahrt
(KW 47). Jetzt zählt erst das Freiwerden der Haltelinie (`ampel/main.py`).

Listing 6: Hall-Sensor vorher, Zählen beim Schließen

```python
if pin in sensors:
    if closed:
        controller.crossing(now, sensors[pin])
```

Listing 7: Hall-Sensor nachher, Zählen beim Freiwerden (ampel/main.py)

```python
if pin in sensors:
    if not closed:
        controller.crossing(now, sensors[pin])
```

## Anhang 5: SPI und Konfiguration

Die Lampen hängen an SPI0, das Display an SPI1. Bei `pixels` leuchten je Farbe zwei LEDs,
Pixel 7 sitzt oben am Stick (`config.toml`).

Listing 8: Lampen und Display in der config.toml

```toml
[lamps]
spi = "/dev/spidev0.0"
brightness = 60
pixels = [[7, 6], [4, 3], [1, 0]]

[display]
spi = "/dev/spidev1.0"
dc = 2
```

Den SPI-Takt ändert niemand, deshalb steht er fest im Code (`ampel/hardware.py`).

Listing 9: Fester SPI-Takt (ampel/hardware.py)

```python
LAMP_SPEED_HZ = 2400000
DISPLAY_SPEED_HZ = 24000000
```

`make validate` merkt sich jeden belegten Pin und bricht ab, wenn einer doppelt vorkommt
(`ampel/config.py`). Das kam dazu, nachdem zwei Sensoren auf demselben Pin lagen (KW 42).

Listing 10: Prüfung auf doppelte Pins (ampel/config.py)

```python
if pin in used:
    raise ConfigError(f"BCM {pin} ist doppelt belegt: {used[pin]} und {name}")
used[pin] = name
```

## Anhang 6: Hauptschleife

Die Schleife ruft alle 50 ms den Regelkreis auf. Ohne die Pause lief der Pi dauerhaft unter
Volllast (KW 48, `ampel/main.py`).

Listing 11: Hauptschleife vorher, ohne Pause

```python
while not stopping:
    controller.step(time.monotonic())
```

Listing 12: Hauptschleife nachher (ampel/main.py)

```python
TICK = 0.05

while not stopping:
    now = time.monotonic()
    controller.step(now)
    if screen:
        screen = draw(screen, controller, now)
    time.sleep(TICK)
```

## Anhang 7: Socket für `ampelctl`

Nach einem Neustart lag die alte Socket-Datei noch da und der Start schlug fehl. Außerdem
durfte `ampelctl` den Socket nicht öffnen (KW 49). Jetzt wird die alte Datei vorher gelöscht
und die Gruppe bekommt Lese- und Schreibrechte (`ampel/api.py`).

Listing 13: Socket anlegen (ampel/api.py)

```python
if os.path.exists(path):
    os.remove(path)
server = socketserver.ThreadingUnixStreamServer(path, Handler)
os.chmod(path, 0o660)
```

## Anhang 8: Neustart durch systemd

Stürzt das Programm ab, startet systemd es nach 2 s neu.
`WantedBy` sorgt dafür, dass der Dienst beim Hochfahren des Pi mitstartet
(`deploy/ampel.service`).

Listing 14: Auszug aus deploy/ampel.service

```ini
[Service]
ExecStart=/usr/bin/python3 -m ampel.main -config /etc/ampel/config.toml
User=ampel
Restart=always
RestartSec=2

[Install]
WantedBy=multi-user.target
```

## Anhang 9: Beispiel für einen Test

`make test` läuft ohne Hardware, statt der Lampen wird nur mitgeschrieben, was angezeigt würde.
Der Test prüft Abnahmekriterium 2: Zwei Autos im Abstand von 0,7 s ergeben ein dicht folgendes
Auto, die Grünzeit steigt von 5 auf 8 s (`ampel/tests/test_rule.py`).

Listing 15: Test der Verlängerung (ampel/tests/test_rule.py)

```python
def test_two_close_vehicles_extend(self):
    now = self.green_phase()
    direction = self.controller.machine.state.phase.directions()[0]
    self.controller.crossing(now, direction)
    self.controller.crossing(now + 0.7, direction)
    self.assertEqual(self.controller.following, 1)
    self.assertEqual(self.controller.rule.target(self.controller.following), 8)
```
