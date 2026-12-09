# Planung der Qualitätssicherung

Wir haben die Qualitätssicherung in zwei Bereiche aufgeteilt. Die projektbezogene
Qualitätssicherung achtet auf Termine, Kosten und Dokumentation, die technische prüft, ob die
Anlage tut, was im Projektzielblatt steht. Kilian schreibt den Code, Ben testet an der
Hardware, den Bau übernimmt die ganze Gruppe.

Tabelle 1: Maßnahmen der Qualitätssicherung

| Bereich | Maßnahme | Wann | Wer |
|---|---|---|---|
| projektbezogen | Meilensteinprüfung: Ist der Meilenstein erreicht? Wenn nicht, Plan anpassen | Ende jedes Vorgangs | Gruppe |
| projektbezogen | Wochendoku mit Fehlschlägen und Lösungen, Abgleich mit dem Balkendiagramm | jede Woche | Kilian |
| projektbezogen | Kostenkontrolle gegen das Budget von 30 € | jede Bestellung | Gruppe |
| projektbezogen | Vier-Augen-Prinzip: Kilian entwickelt, Ben testet und liest Schaltplan und Pinbelegung gegen | laufend | Kilian, Ben |
| projektbezogen | Dokumentation gegen den Code abgleichen und gegenlesen | KW 50 und 51 | Kilian, Ben |
| technisch | Probedruck einer Ampel und des Display-Case, Bohrmaße von der DIN-A3-Vorlage abnehmen | V2 | Gruppe |
| technisch | Test mit einem Sensor und einem Auto, bevor alle eingebaut werden | V3 | Ben |
| technisch | `make validate` prüft die Konfiguration auf doppelte Pins, Tippfehler und falsche Werte (Anhang 5) | vor dem Verkabeln | Kilian |
| technisch | Selbsttest: alle Lampen, Sensoren, Schalter und das Display | nach dem Verkabeln | Ben |
| technisch | `make test` prüft Signalfolge, Konfliktmatrix, Regel und Schalter ohne Hardware (Anhang 9) | vor jedem Commit | Kilian |
| technisch | Test des Regelkreises und der Verlängerung an der echten Kreuzung | V6 | Ben |
| technisch | Abnahme nach den sechs Abnahmekriterien | 16.12. | Gruppe |

Zusätzlich prüft das Programm im Betrieb vor jeder Ausgabe, dass keine kreuzenden Richtungen
gleichzeitig Grün haben. Ist das doch der Fall, geht die Anlage in den Notzustand (Anhang 1).

# Soll-Konzept

Das Soll-Konzept beschreibt den Stand zu Projektbeginn aus Projektzielblatt, Projektauftrag
und Terminplanung.

Eine Modellkreuzung mit vier Zufahrten soll sich selbst steuern: Sie erkennt Fahrzeuge
magnetisch, gibt der stärker befahrenen Richtung mehr Grün und zeigt die Grünzeiten auf einem
2,4-Zoll-Display an. Zwischenziele sind ein erfolgreicher Test des Regelkreises, die
gedruckten Ampeln und das Display-Case sowie der Nachweis der Verlängerung.
Das Projekt endet am 16.12., das Budget beträgt 30 €.

Tabelle 2: Anforderungen

| Nr. | Anforderung |
|---|---|
| A1 | Vier Ampeln aus je drei LEDs, deutsche Signalfolge, zwei Phasen (Nord/Süd, Ost/West), Gelb 3 s, Allrot 2 s, Rot-Gelb 1 s |
| A2 | Ein Reed-Kontakt je Zufahrt erkennt den Magneten im Auto |
| A3 | Grundgrünzeit 5 s, je dicht folgendem Auto 3 s mehr, höchstens 20 s |
| A4 | Display zeigt die vier Grünzeiten, Hauptschalter und Notschalter mit gelbem Blinken |
| A5 | Konfliktprüfung vor jeder Ausgabe |
| A6 | Raspberry Pi, Programmiersprache Go, etwa 2700 Zeilen Code, Start als Systemdienst |
| A7 | Kreuzungsplatte, Ampeln und Autos aus dem 3D-Drucker |

Abnahmekriterien: Die Kreuzung läuft ohne Eingriff (1), zwei dicht folgende Autos verlängern
sichtbar um 3 s (2), einzelne nicht (3), der Notschalter lässt gelb blinken (4), kreuzende
Richtungen haben nie gleichzeitig Grün (5) und der Pi startet ohne Tastatur selbst (6).

Tabelle 3: Terminplanung mit Meilensteinen

| Nr. | Vorgang | Geplant | Meilenstein |
|---|---|---|---|
| V1 | Projekt-Setup | KW 41 | Aufgaben und Rollen festgelegt |
| V2 | Hardware und 3D-Druck | KW 42, 45 | Ampeln, Platte und Autos fertig |
| V3 | Elektronik und Verkabelung | KW 46 | Selbsttest erfolgreich |
| V4 | Basis-Regelkreis | KW 47 | Kreuzung läuft mit Grundgrünzeit |
| V5 | Adaptive Logik | KW 48 | Verlängerung funktioniert |
| V6 | Systemtests | KW 49 | Abnahmekriterien bestanden |
| V7 | Dokumentation | KW 50, 51 | Abgabe am 16.12. |

KW 43 und 44 waren Herbstferien.

# Soll-Ist-Vergleich

Tabelle 4: Abweichungen bei der Umsetzung

| Soll | Ist | Grund | Folge |
|---|---|---|---|
| Go | Python 3.11 | ist auf dem Pi schon installiert, läuft ohne Übersetzen | leichter zu erklären |
| 12 einzelne LEDs | 4 WS2812-Sticks | eine Datenleitung statt zwölf, passen genau ins Ampelgehäuse | eigener Treiber für die Sticks |
| Reed-Kontakte | Hall-Sensoren A3144 | keine Kontakte, die prellen oder verschleißen | erst das Freiwerden der Haltelinie zählt als Durchfahrt (Anhang 4) |
| gedruckte Platte | Korpus aus MDF und Vollholz | stabiler, passt in einem Stück | Löcher bohren, Kanäle fräsen |
| — | Lampen an SPI0, Display an SPI1 | Sticks reagierten an SPI1 nicht | Pinbelegung angepasst (Anhang 5) |
| — | zusätzlich `ampelctl` | Zustand und Schalter über die Kommandozeile | — |

Alle übrigen Anforderungen sind wie geplant umgesetzt und durch 54 automatische Tests
abgedeckt. Wie die Verlängerung umgesetzt ist, steht in Anhang 3.

Tabelle 5: Geplante und tatsächliche Termine

| Nr. | Geplant | Tatsächlich | Bemerkung |
|---|---|---|---|
| V1 | KW 41 | KW 41 | |
| V2 | KW 42, 45 | bis KW 49 | eine Ampel ging kaputt, Magnete erst am 02.12. bestellt |
| V3 | KW 46 | KW 47 bis 50 | Sensoren werden in KW 50 eingebaut |
| V4 | KW 47 | KW 45, 46 | früher fertig |
| V5 | KW 48 | KW 46, 47 | früher fertig |
| V6 | KW 49 | KW 50 | Test an der Kreuzung, sobald die Magnete da sind |
| V7 | KW 50, 51 | KW 50, 51 | |

Die Software war früher fertig als geplant, die Hardware später. Die gewonnene Zeit nutzen
wir für die Hardware, sodass der 16.12. gehalten wird.

Die Abnahmekriterien 1 bis 5 sind durch die automatischen Tests abgedeckt und werden in KW 50
an der Kreuzung geprüft. Kriterium 6 prüfen wir nicht eigens, die Anlage startet als
Systemdienst mit dem Pi (Anhang 8).

Die Kosten liegen bei 29 € (21 € Elektronik und Material, 8 € Magnete), das Budget von 30 €
wird eingehalten. Das Projektzielblatt beschreibt noch den Planungsstand und wird in KW 50
angepasst.

# Quellen

- Mofantastico: Traffic Lights (Ampel) for Arduino / ESP32 & Co., Printables, Modell 864750, https://www.printables.com/model/864750
- Datenblätter WS2812B (Worldsemi), A3144 (Allegro MicroSystems), ILI9341 (Ilitek)
- gpiozero-Dokumentation, https://gpiozero.readthedocs.io
- Raspberry Pi Documentation, config.txt, https://www.raspberrypi.com/documentation/computers/config_txt.html
- Python-Dokumentation, tomllib, https://docs.python.org/3/library/tomllib.html
- systemd.service, Handbuchseite, https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html
- Python-Dokumentation, unittest, https://docs.python.org/3/library/unittest.html
- Google Gemini: Entwurf des Modellautos und DIN-A3-Draufsicht
- OpenSCAD: Modellierung des Modellautos
