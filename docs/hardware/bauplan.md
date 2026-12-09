# Bauplan

Sechs Schritte, nach jedem wird geprüft. Wer erst alles zusammenbaut und dann testet, sucht
Fehler in vierzig Verbindungen statt in sechs.

Werkzeug: Lotkolben, Seitenschneider, Abisolierzange, Multimeter mit Durchgangsprüfung.

## Schritt 0: Software zuerst

Noch bevor gebohrt wird, läuft die Steuerung auf dem Pi.

```
git clone git@github.com:kwagnerkies/Ampelschaltung.git ampel && cd ampel
make install
sudo systemctl stop ampel
```

Der Dienst wird für die Bauschritte angehalten. Gearbeitet wird mit

```
sudo -u ampel PYTHONPATH=/usr/local/lib/ampel python3 -m ampel.main \
  -config /etc/ampel/config.toml -selftest
```

Dieser Befehl ist ab jetzt dein Messgerät: er zeigt jede Lampe einzeln und druckt jede
Sensorflanke.

## Schritt 1: Masse und Stromversorgung

Breakout auf die Lochrasterplatine stecken, eine durchgehende Masseschiene löten. Alle
Rückleitungen von Sticks, Sensoren und Schaltern gehen später hierhin.

Prüfen: Durchgang zwischen Masseschiene und Pin 6 der Stiftleiste.

Fehlt die gemeinsame Masse, verhält sich später alles zufällig. Das ist der häufigste
Fehler beim Aufbau.

## Schritt 2: Ein Ampelkopf

Erst einen einzigen Kopf, nicht alle vier.

Den WS2812-Stick in das gedruckte Gehäuse schieben und drei Leitungen anlöten: 5 V an Pin 2,
GND an die Masseschiene, DI an BCM 10 (Pin 19).

SPI0 muss eingeschaltet sein, sonst passiert nichts. `make install` hat
`dtparam=spi=on` bereits in die `config.txt` eingetragen (`/boot/firmware/config.txt`,
bei älteren Systemen `/boot/config.txt`); wirksam wird es erst nach einem Neustart:

```
grep spi=on /boot/firmware/config.txt /boot/config.txt
sudo reboot
```

Prüfen: `-selftest` laufen lassen. Im ersten Gehäuse muss nacheinander das obere Fenster rot,
das mittlere gelb und das untere grün leuchten. Erscheint ein Licht neben dem Fenster statt
darin, passt die Pixelzuordnung nicht zu deinem Druck: dann in der Konfiguration
`pixels` im Abschnitt `[lamps]` auf die Nummern setzen, die tatsächlich hinter den Fenstern sitzen. Bleibt alles dunkel, prüfe die Datenleitung und ob SPI0 aktiv ist.

## Schritt 3: Die restlichen drei Köpfe

Die Sticks werden durchgeschleift: DO des ersten an DI des zweiten, und so weiter. 5 V und
Masse gehen an jeden Stick parallel. Reihenfolge Nord, Ost, Süd, West.

Prüfen: der Selbsttest läuft alle zwölf Lampen einzeln durch, Stick für Stick. Leuchtet
der falsche Kopf, ist die Kette in anderer Reihenfolge gesteckt; dann entweder umstecken oder
die Zufahrten in der Konfiguration tauschen.

## Schritt 4: Die vier Hall-Sensoren

Ein A3144 je Zufahrt, unmittelbar an der Haltelinie, flach in den Kanal unter der Platte, die
beschriftete Seite nach oben zur Fahrbahn.

Drei Leitungen je Sensor: VCC an 5 V, GND an die Masseschiene, OUT an die GPIO-Leitung.

| Zufahrt | OUT an BCM | Pin der Leiste |
|---|---|---|
| Nord | 23 | 16 |
| Ost | 24 | 18 |
| Süd | 25 | 22 |
| West | 3 | 5 |

Keinen Widerstand von OUT nach 5 V setzen. Der Ausgang zieht nur nach Masse, den Rest macht
der interne Pull-up des Pi; ein eigener Pull-up gegen 5 V würde den Pin beschädigen.

Beim Löten die Drähte mit einer Zange als Wärmeableiter halten. Vor dem Kleben mit
Kaptonband fixieren und mit einem Testfahrzeug prüfen.

Die Fahrbahndecke über dem Sensor dünn halten, 1,2 bis 1,6 mm. **Alle Magnete gleich herum
einlegen**: der A3144 reagiert nur auf einen Pol. Erst ein Testfahrzeug bauen, beide Seiten
ausprobieren, dann die Serie drucken.

Prüfen: Fahrzeug über jede Haltelinie schieben. Der Selbsttest muss die passende BCM-Nummer
melden, geschlossen beim Darüberfahren und offen danach. Meldet ein Sensor nie, ist meist der
Magnet falsch herum.

## Schritt 5: Die beiden Schalter

Beide Schalter verbinden ihren Pin mit Masse.

| Schalter | BCM | Pin der Leiste | geschlossen bedeutet |
|---|---|---|---|
| Hauptschalter | 4 | 7 | Anlage läuft |
| Notschalter | 27 | 13 | Gelbblinken |

Prüfen: im Selbsttest meldet jeder Schalter beim Umlegen eine Flanke. Die Steuerung
entprellt mit 15 ms; meldet ein Schalter trotzdem mehrere Flanken, prellt er länger und
sollte getauscht werden.

## Schritt 6: Die Anzeige

Acht Leitungen, alle mit Jumperkabeln.

| Modul | BCM | Pin der Leiste |
|---|---|---|
| VCC | 3,3 V | 1 |
| GND | Masse | 6 |
| CS | 18 | 12 |
| RESET | 3,3 V | 17 |
| DC (RS) | 2 | 3 |
| SDI (MOSI) | 20 | 38 |
| SCK | 21 | 40 |
| LED | 3,3 V | 17 |

RESET und LED gehen fest auf 3,3 V. Der Treiber setzt den Controller per Befehl zurück.

SPI1 muss aktiv sein. Auch `dtoverlay=spi1-1cs` hat `make install` schon eingetragen.

Prüfen: der Selbsttest zeigt zuerst ein Testbild mit vier mal **88** in Grün, Rot, Gelb und
Weiß. Ist Rot blau, sind
die Farbkanäle des Moduls vertauscht; dann in `ampel/driver/tft.py` bei `LANDSCAPE` das
BGR-Bit löschen, also `0x20` statt `0x28`.

## Abschluss

```
sudo systemctl start ampel
journalctl -u ampel -f
```

Dann die Abnahme nach `docs/projektziel.md`: zwei Autos dicht hintereinander verlängern
sichtbar, vereinzelte nicht, Notschalter blinkt gelb, Neustart fängt bei Allrot an.

Zuletzt alle Leitungen unter der Platte mit Kabelbindern sichern. Die häufigste Störung bei
solchen Aufbauten ist eine abgerissene Litze, nicht der Code.

## Wenn etwas nicht geht

| Symptom | Ursache |
|---|---|
| Alle Sticks bleiben dunkel | SPI0 nicht aktiv, Datenleitung oder 5 V fehlt |
| Nur der erste Stick leuchtet | DO zu DI der Kette nicht verbunden |
| Erste LED flackert oder falsche Farbe | Pegel der Datenleitung, Pegelwandler nötig |
| Falscher Kopf leuchtet | Kette in anderer Reihenfolge gesteckt |
| Ein Sensor meldet dauernd geschlossen | Magnet liegt zu nah am Sensor |
| Ein Sensor meldet nie | Magnet falsch herum, Decke zu dick, oder Sensor an 3,3 V statt 5 V |
| Display bleibt dunkel | SPI1 nicht aktiv, oder Nutzer `ampel` nicht in der Gruppe `spi`; Grund im Journal |
| Alles blinkt gelb | Notschalter liegt um, oder die Sicherheitsprüfung hat angeschlagen |
| Alles dunkel | Hauptschalter offen |
| `device or resource busy` | der Dienst läuft noch, erst `systemctl stop ampel` |
