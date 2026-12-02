# Planung der Qualitätssicherung

Damit am Ende eine Kreuzung steht, die zuverlässig funktioniert, haben wir die
Qualitätssicherung in zwei Bereiche aufgeteilt. Die projektbezogene Qualitätssicherung achtet
darauf, dass wir Termine, Kosten und Meilensteine einhalten und dass die Dokumentation zum
Projekt passt. Die technische Qualitätssicherung prüft, ob die Anlage das tut, was im
Projektzielblatt steht.

Kilian schreibt den Code und die Dokumentation. Ben testet an der Hardware und meldet Fehler
zurück. Den Bau der Kreuzung, der Ampeln und der Modellautos übernimmt die ganze Gruppe.

## Projektbezogene Qualitätssicherung

Tabelle 1: Maßnahmen der projektbezogenen Qualitätssicherung

| Maßnahme | Was wird geprüft | Wann | Wer |
|---|---|---|---|
| Meilensteinprüfung | Ist der Meilenstein erreicht? Falls nicht: Ursache, Auswirkung auf die nächsten Vorgänge, Plan anpassen | am Ende jedes Vorgangs | Gruppe |
| Wochendoku | Was haben wir gemacht, was hat nicht funktioniert und wie haben wir es gelöst | jede Woche | Kilian |
| Abgleich mit dem Balkendiagramm | Stand der Arbeit gegen die Terminplanung | jede Woche | Gruppe |
| Kostenkontrolle | jede Ausgabe gegen das Budget von 30 €, vor jeder Bestellung Restbudget prüfen | bei jeder Bestellung | Gruppe |
| Vier-Augen-Prinzip | Kilian entwickelt, Ben testet; Schaltplan und Pinbelegung lesen beide gegen | laufend | Kilian, Ben |
| Versionsverwaltung | Code und Dokumentation liegen in Git, jede Änderung ist nachvollziehbar | bei jeder Änderung | Kilian |
| Dokumentation aktuell halten | ändern sich Pinbelegung, Hardware oder Verhalten, werden Plan, Pinplan und Schaltplan gleich mit angepasst | bei jeder Änderung | Kilian |
| Abgleich Dokumentation und Code | Dateien, Zeilenzahlen, Anzahl der Tests und Pinbelegung stimmen mit dem Code überein | KW 50 | Kilian |
| Gegenlesen | Rechtschreibung, Verständlichkeit, Gestaltung nach Vorgabe | KW 51 | Ben |
| Nachbau nach Anleitung | Installation nur mit der Aufbauanleitung auf einem frisch eingerichteten Pi | KW 50 | Ben |

## Technische Qualitätssicherung

Tabelle 2: Maßnahmen der technischen Qualitätssicherung

| Maßnahme | Was wird geprüft | Wann | Wer |
|---|---|---|---|
| Probedruck | eine Ampel und das Display-Case zuerst einzeln drucken und anpassen, bevor alle gedruckt werden | V2 | Gruppe |
| Maße aus der Vorlage | die DIN-A3-Draufsicht mehrmals ausdrucken und davon die Bohrmaße der Ampeln (4 x 4 cm) und den Verlauf der Sensorkanäle abnehmen | V2 | Gruppe |
| Test mit einem Sensor | ein Sensor und ein Modellauto mit Magnet, bevor die ganze Kreuzung gebaut wird; alle Magnete gleich herum einsetzen | V3 | Ben |
| Schaltplan prüfen | Pinbelegung und Schaltplan vor dem Verkabeln zu zweit prüfen, damit nichts durchbrennt | V3 | Kilian, Ben |
| Konfiguration prüfen | `make validate` findet doppelt belegte Pins, Pins auf SPI-Leitungen, Tippfehler, fehlende Einträge und unzulässige Werte | vor dem Verkabeln und bei jeder Änderung | Kilian |
| Selbsttest der Hardware | alle zwölf Lampen, vier Sensoren, beide Schalter und das Display | nach dem Verkabeln | Ben |
| Automatische Tests | `make test` prüft Signalfolge, Konfliktmatrix, Regel, Schalter, Treiber, Anzeige und Konfiguration ohne Hardware | vor jedem Commit | Kilian |
| Sicherheitsprüfung im Betrieb | vor jeder Ausgabe an die Lampen werden Konfliktmatrix und Signalfolge geprüft, bei einem Fehler geht die Anlage in den Notzustand | im Betrieb | Programm |
| Test des Regelkreises | Sensor, Verarbeitung und Ampel zusammen an der echten Kreuzung | V6 | Ben |
| Nachweis der Verlängerung | zwei dicht folgende Autos verlängern um 3 s, ein einzelnes nicht, das Display zählt mit | V6 | Ben |
| Dauerlauf | die Kreuzung läuft eine Stunde ohne Eingriff und ohne Fehlermeldung | V6 | Ben |
| Kaltstart | nach dem Einschalten steuert der Pi ohne Tastatur und Bildschirm | V6 | Ben |
| Abnahme | die sechs Abnahmekriterien aus dem Projektzielblatt | 16.12. | Gruppe |

# Soll-Konzept

Das Soll-Konzept beschreibt den Stand, den wir zu Projektbeginn geplant haben. Es stützt sich
auf das Projektzielblatt, den Projektauftrag und die Terminplanung.

## Ziele

Als Grobziel soll sich eine Modellkreuzung mit vier Zufahrten selbst steuern. Sie erkennt
Fahrzeuge, gibt der stärker befahrenen Richtung mehr Grün und zeigt ihre Entscheidung auf
einem Display an.

Daraus haben wir drei Unterziele abgeleitet:

- Konstruktion der Kreuzung, sodass Modellautos magnetisch erfasst werden.
- Programmierung eines Algorithmus, der eine Grundgrünzeit bis zu einem Maximum verlängert.
- Anschluss eines 2,4-Zoll-Displays, das die Grünzeiten anzeigt.

Als Zwischenziele haben wir festgelegt:

- Erfolgreicher Test des Regelkreises.
- Aufbau der 3D-gedruckten Teile: vier Ampeln und ein Display-Case.
- Nachweis der adaptiven Zeitverlängerung.
- Kommentare im Code, damit er sich leicht erklären lässt.

Das Projekt soll am 16.12. abgeschlossen sein. Das Budget beträgt 30 €.

## Funktionale Anforderungen

Tabelle 3: Funktionale Anforderungen

| Nr. | Anforderung |
|---|---|
| F1 | Vier Ampeln aus je drei LEDs zeigen die deutsche Signalfolge Rot, Rot-Gelb, Grün, Gelb, Rot |
| F2 | Zwei Freigabephasen: erst Nord und Süd, dann Ost und West |
| F3 | Feste Zwischenzeiten: Gelb 3 s, Allrot 2 s, Rot-Gelb 1 s |
| F4 | Ein Reed-Kontakt je Zufahrt erkennt den Magneten im Modellauto; ein Auto gilt als durchgefahren, wenn es die Haltelinie wieder freigibt |
| F5 | Grundgrünzeit 5 s, für jedes Auto, das innerhalb von 2 s auf seinen Vordermann folgt, 3 s mehr, höchstens 20 s |
| F6 | Ein 2,4-Zoll-Display zeigt die vier Grünzeiten im Kreuz in der Farbe der jeweiligen Ampel, die Restzeit zählt herunter |
| F7 | Hauptschalter: aus sind alle Ampeln dunkel, an beginnt die Anlage mit Allrot |
| F8 | Notschalter: alle gelben Lampen blinken im Sekundentakt, danach beginnt die Anlage mit Allrot |
| F9 | Vor jeder Ausgabe prüft eine Konfliktmatrix, dass keine kreuzenden Richtungen gleichzeitig Grün haben |
| F10 | Ein Watchdog schaltet in den Notzustand, wenn der Regelkreis länger als 500 ms hängt |

Nicht zum Projekt gehören Fußgängerampeln, Abbiegespuren, die Auswertung von Wartezeiten und
eine Steuerung über das Netzwerk.

## Hardware und Software

Tabelle 4: Geplante Hardware und Software

| Nr. | Geplant |
|---|---|
| H1 | Raspberry Pi 2 B oder Pi 3 mit Raspberry Pi OS Lite |
| H2 | 12 einzelne LEDs mit Vorwiderstand, jede an einem eigenen GPIO-Pin |
| H3 | 4 Reed-Kontakte |
| H4 | 2 Kippschalter und ein TFT-Display mit ILI9341 über SPI |
| H5 | Kreuzungsplatte, Ampelmasten und Modellautos aus dem 3D-Drucker |
| S1 | Programmiersprache Go |
| S2 | Regelkreis ohne Hardware testbar |
| S3 | etwa 2700 Zeilen Code und 2000 Zeilen Tests |
| S4 | Start als Systemdienst, auch nach einem Stromausfall |

## Abnahmekriterien

1. Nach dem Einschalten läuft die Kreuzung dauerhaft die deutsche Signalfolge, ohne Eingriff.
2. Zwei dicht hintereinander geschobene Modellautos verlängern die Freigabe sichtbar um 3 s,
   die Zahl auf dem Display springt mit.
3. Einzelne Fahrzeuge verlängern nicht.
4. Der Notschalter lässt alle gelben Lampen blinken und hält den Ablauf an; zurückgelegt
   beginnt die Anlage mit Allrot.
5. Kreuzende Richtungen haben nie gleichzeitig Grün.
6. Der Pi steuert nach einem Kaltstart ohne Tastatur und Bildschirm selbstständig.

## Terminplanung und Meilensteine

Tabelle 5: Vorgänge und Meilensteine laut Balkendiagramm

| Nr. | Vorgang | Geplant | Meilenstein |
|---|---|---|---|
| V1 | Projekt-Setup | KW 41 | M1: Aufgaben, Rollen und Aufbau des Codes festgelegt |
| V2 | Hardware-Montage und 3D-Druck | KW 42 und 45 | M2: Ampeln, Display-Case, Kreuzungsplatte und Modellautos fertig |
| V3 | Elektronik und Verkabelung | KW 46 | M3: Selbsttest zeigt alle Lampen, Sensoren, Schalter und das Display |
| V4 | Software-Basis-Regelkreis | KW 47 | M4: Kreuzung läuft dauerhaft mit der Grundgrünzeit |
| V5 | Software-Adaptive Logik | KW 48 | M5: dicht folgende Autos verlängern die Grünphase |
| V6 | Systemtests und Fehlerbehebung | KW 49 | M6: alle Abnahmekriterien an der Kreuzung bestanden |
| V7 | Projektdokumentation | KW 50 und 51 | M7: Abgabe am 16.12. |

In KW 43 und 44 waren Herbstferien, dort ist nichts eingeplant.

# Soll-Ist-Vergleich

Der Vergleich gibt den Stand am Ende von KW 49 wieder.

## Ziele

Tabelle 6: Soll-Ist-Vergleich der Ziele

| Ziel | Ist-Stand |
|---|---|
| Kreuzung mit magnetischer Erfassung | Der Korpus aus MDF mit Seiten aus Vollholz ist fertig, die DIN-A3-Draufsicht ist aufgeklebt und die Löcher für die Ampeln sind gebohrt. Die Magnete sind bestellt, danach werden die Sensorkanäle gefräst. |
| Algorithmus zur Verlängerung | fertig in `rule.py` |
| Display anschließen | fertig, das Display hängt an SPI1 |
| Test des Regelkreises | 54 automatische Tests laufen fehlerfrei; der Test an der Kreuzung folgt in KW 50, sobald die Magnete da sind |
| 3D-Druck | vier Ampeln und das Display-Case sind gedruckt, eine Ampel mussten wir nach einem Bruch neu drucken |
| Nachweis der Verlängerung | in den automatischen Tests nachgewiesen, an der Kreuzung in KW 50 |
| Kommentare im Code | geändert: statt Kommentaren beschreibt `docs/architektur.md` jede Datei und jede Entscheidung |
| Termin 16.12. | wird gehalten |
| Budget 30 € | 29 € ausgegeben |

## Funktionen

Tabelle 7: Soll-Ist-Vergleich der Funktionen

| Nr. | Ist-Stand | Nachweis |
|---|---|---|
| F1 | umgesetzt, die Lampen sind WS2812-Sticks statt einzelner LEDs | `test_signal`, `test_control` |
| F2 | umgesetzt im Zustandsautomaten | `test_control` |
| F3 | umgesetzt, die Zeiten stehen in der Konfiguration | `test_control` |
| F4 | umgesetzt mit Hall-Sensoren A3144 statt Reed-Kontakten | `test_control` |
| F5 | umgesetzt in `rule.py` | `test_rule` |
| F6 | umgesetzt, nur geänderte Ziffern werden neu gezeichnet | `test_display` |
| F7 | umgesetzt | `test_control` |
| F8 | umgesetzt | `test_control` |
| F9 | umgesetzt, zusätzlich wird geprüft, dass auf Grün immer Gelb folgt | `test_signal`, `test_control` |
| F10 | gestrichen, siehe Abweichungen | |
| zusätzlich | `ampelctl` zeigt den Zustand an und schaltet die Anlage über die Kommandozeile | `test_api` |

## Hardware und Software

Tabelle 8: Soll-Ist-Vergleich von Hardware und Software

| Nr. | Geplant | Umgesetzt |
|---|---|---|
| H2 | 12 einzelne LEDs | 4 WS2812-Sticks an einer Datenleitung, je zwei LEDs pro Farbe |
| H3 | 4 Reed-Kontakte | 4 Hall-Sensoren A3144 |
| H4 | Schalter und Display | wie geplant |
| H5 | Platte aus dem 3D-Drucker | Korpus aus MDF und Vollholz, Ampeln und Autos gedruckt |
| S1 | Go | Python 3.11 |
| S2 | ohne Hardware testbar | wie geplant |
| S3 | etwa 2700 Zeilen Code, 2000 Zeilen Tests | 1096 Zeilen Code, 642 Zeilen Tests |
| S4 | Systemdienst | wie geplant |

## Abweichungen und Anpassungen

Tabelle 9: Abweichungen, Gründe und Folgen

| Abweichung | Grund | Folge |
|---|---|---|
| Python statt Go | Python ist auf dem Pi schon installiert und der Code läuft ohne Übersetzen. Außerhalb der Standardbibliothek brauchen wir nur `gpiozero`. | Der Code ist deutlich kürzer als geplant und leichter zu erklären. |
| WS2812-Sticks statt einzelner LEDs | Eine Datenleitung statt zwölf, keine Vorwiderstände, und die Sticks passen genau in das Ampelgehäuse. | Wir brauchten einen eigenen Treiber für die Sticks. |
| Lampen an SPI0, Display an SPI1 | Am Pi 3 haben die Sticks an SPI1 nicht reagiert. | Pinbelegung, Schaltplan und Konfiguration haben wir angepasst. |
| Hall-Sensor statt Reed-Kontakt | Der Hall-Sensor hat keine Kontakte, die prellen oder verschleißen. | Ein stehendes Auto hält den Sensor dauerhaft aktiv. Deshalb zählt erst das Freiwerden der Haltelinie als Durchfahrt. |
| kein Watchdog | Die Hauptschleife wartet nicht auf Eingaben, Sensoren und Befehle kommen in eigenen Threads an. Stürzt das Programm ab, startet systemd es nach 2 s neu. | Anforderung F10 entfällt. |
| keine Kommentare im Code | Gut gewählte Namen erklären den Code. Die Erklärung steht gesammelt in `docs/architektur.md`, dort findet man zu jeder Frage die passende Stelle im Code. | Das Ziel „leicht erklären und finden“ erreichen wir über die Architekturbeschreibung. |
| Konfiguration vereinfacht | Einstellungen wie SPI-Takt, Ausrichtung des Displays oder das Abschalten von Display und Schnittstelle hat nie jemand geändert. | Die Werte stehen jetzt fest im Code, die Konfigurationsdatei ist kürzer und muss vollständig sein. Der Code ist dadurch noch einmal kürzer geworden. |
| MDF statt Druck | MDF ist stabiler und passt in einem Stück, die gedruckte Platte hätte aus mehreren Teilen bestanden. | Die Löcher werden gebohrt und die Sensorkanäle gefräst. |
| Hardware später fertig | Eine Ampel ist kaputtgegangen und musste neu gedruckt werden, die Magnete haben wir erst nach dem Druck der Autos bestellt. | Der Systemtest verschiebt sich von KW 49 in KW 50. |

## Termine und Meilensteine

Tabelle 10: Soll-Ist-Vergleich der Termine

| Nr. | Vorgang | Geplant | Tatsächlich | Meilenstein |
|---|---|---|---|---|
| V1 | Projekt-Setup | KW 41 | KW 41 | M1 in KW 41 erreicht |
| V2 | Hardware und 3D-Druck | KW 42 und 45 | KW 42 bis 49 | Ampeln, Display-Case, Korpus und Autos fertig; die Sensorkanäle folgen in KW 50 |
| V3 | Elektronik und Verkabelung | KW 46 | KW 47 bis 50 | Pinbelegung in KW 47 umgestellt, Einbau der Sensoren in KW 50 |
| V4 | Basis-Regelkreis | KW 47 | KW 45 und 46 | M4 in KW 46 erreicht |
| V5 | Adaptive Logik | KW 48 | KW 46 und 47 | M5 in KW 47 erreicht |
| V6 | Systemtests | KW 49 | KW 42 bis 50 | automatische Tests laufend, Test an der Kreuzung in KW 50 |
| V7 | Dokumentation | KW 50 und 51 | KW 41 bis 51 | Abgabe am 16.12. |

Die Software war früher fertig als geplant, die Hardware später. Weil die Software schon
steht, kann die freie Zeit den Verzug bei der Hardware ausgleichen. In KW 50 laufen deshalb
Systemtest und Dokumentation parallel. KW 51 bleibt als Puffer bis zur Abgabe.

## Abnahmekriterien

Alle sechs Kriterien sind durch automatische Tests abgedeckt. An der Kreuzung werden sie in
KW 50 geprüft und bei der Vorführung am 16.12. gezeigt.

Tabelle 11: Nachweis der Abnahmekriterien

| Nr. | Nachweis im Test | Nachweis an der Kreuzung |
|---|---|---|
| 1 | vollständige Phasenfolge über eine Minute in `test_control` | Dauerlauf über eine Stunde |
| 2 | dicht folgende Autos verlängern in `test_rule` und `test_control` | zwei Autos dicht hintereinander schieben |
| 3 | einzelne Autos verlängern nicht in `test_rule` | ein einzelnes Auto schieben |
| 4 | Notschalter in `test_control` | Notschalter umlegen und zurücklegen |
| 5 | jedes Signalbild über zwei Minuten geprüft in `test_control` | während des Dauerlaufs beobachten |
| 6 | | Pi vom Strom trennen und wieder einschalten |

## Kosten

Tabelle 12: Kosten

| Posten | Betrag |
|---|---|
| Elektronik, Filament und Kleinteile | 21 € |
| Magnete | 8 € |
| Summe | 29 € |
| Budget | 30 € |

Das Budget wird eingehalten. Für Ersatzteile ist kein Geld mehr übrig, deshalb haben wir
Sensoren und LED-Sticks gleich mit Reserve bestellt.

## Dokumentation

Bei der Durchsicht ist aufgefallen, dass das Projektzielblatt noch den Planungsstand
beschreibt (Go, einzelne LEDs, Reed-Kontakte, Watchdog). Es wird in KW 50 an den
tatsächlichen Stand angepasst. Die Dateiliste und die Zeilenzahlen in der
Architekturbeschreibung stimmen mit dem Code überein.

# Quellen

- Mofantastico: Traffic Lights (Ampel) for Arduino / ESP32 & Co., Printables, Modell 864750, https://www.printables.com/model/864750
- Worldsemi: Datenblatt WS2812B
- Allegro MicroSystems: Datenblatt A3144
- Ilitek: Datenblatt ILI9341
- gpiozero-Dokumentation, https://gpiozero.readthedocs.io
- Raspberry Pi Documentation, config.txt, https://www.raspberrypi.com/documentation/computers/config_txt.html
- Python-Dokumentation, tomllib, https://docs.python.org/3/library/tomllib.html
- Google Gemini: Entwurf des Modellautos und Erstellung der DIN-A3-Draufsicht der Kreuzung
- OpenSCAD: Modellierung des Modellautos
