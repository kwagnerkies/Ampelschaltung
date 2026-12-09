# Architektur, Lesepfad durch den Code

Diese Seite ist zum Erklären gedacht. Sie führt durch die Entscheidungen, die den Code
erklären, und nennt zu jeder die Stelle.

## Die Idee in fünf Sätzen

Hall-Sensoren an den Haltelinien melden, wann ein Fahrzeug die Kreuzung überfährt. Fährt
eines dicht hinter seinem Vorgänger über dieselbe Linie, verlängert das die laufende
Freigabe um eine feste Stufe, begrenzt durch die Höchstgrünzeit. Ein Phasenautomat setzt die
Freigaben in Signalbilder um, die unmittelbar vor der Hardware gegen eine Konfliktmatrix
geprüft werden. Ein Display zeigt die vier Grünzeiten im Kreuz, zwei Kippschalter schalten
Anlage und Notzustand. Die Lampen sind vier WS2812-Sticks an einer Datenleitung.

## Die Dateien

| Datei | Zeilen | Aufgabe |
|---|---|---|
| `ampel/signal.py` | 71 | Signalbilder, deutsche Folge, Konfliktmatrix |
| `ampel/phase.py` | 100 | Phasen, Abschnitte, Zwischenzeiten, Zustandsautomat |
| `ampel/rule.py` | 11 | die ganze adaptive Regel |
| `ampel/control.py` | 198 | Regelkreis, Ausgabe, Schalter, Notzustand, Zustand für Anzeige |
| `ampel/driver/spi.py` | 20 | SPI-Zugriff über ioctl |
| `ampel/driver/ws2812.py` | 37 | Lampenkette, drei SPI-Bits je WS2812-Bit |
| `ampel/driver/tft.py` | 64 | ILI9341 mit Startfolge und Rechteckfüllung |
| `ampel/driver/gpio.py` | 39 | sieben Leitungen über gpiozero: Sensoren, Schalter, DC |
| `ampel/driver/selftest.py` | 53 | Selbsttest von Anzeige, Lampen und Sensoren |
| `ampel/display.py` | 91 | vier Zahlen im Kreuz, Ziffern aus sieben Segmenten |
| `ampel/api.py` | 70 | Schnittstelle über einen Unix-Socket |
| `ampel/config.py` | 97 | TOML laden, Pins und Werte prüfen |
| `ampel/hardware.py` | 33 | Lampenkette und Anzeige öffnen |
| `ampel/main.py` | 123 | Verdrahtung, Kommandozeile |
| `ampelctl` | 84 | Bedienung von der Kommandozeile |

## Die neun Entscheidungen

**1. Sicherheit unmittelbar vor der Ausgabe.** `signal.check` prüft jedes Signalbild gegen die
Konfliktmatrix, `Output.show` in `control.py` ist der einzige Weg zu den Lampen. Die Prüfung
liegt bewusst nicht in der Regel: eine fehlerhafte Regel soll nicht gefährlich werden können.
Zusätzlich prüft `Aspect.can_follow` die deutsche Signalfolge, ein Sprung von Grün auf Rot
ohne Gelb wird abgewiesen.

**2. Zwischenzeiten sind keine Stellgröße.** `Machine.advance` kennt Gelb, Allrot und RotGelb
mit festen Dauern. Die Regel sagt nur, ob die laufende Freigabe endet.

**3. Nur eine Regel.** `rule.py` sind elf Zeilen: Grundzeit plus eine Verlängerung je
Fahrzeug, das binnen der Folgezeit auf seinen Vorgänger folgt, gedeckelt durch die
Höchstgrünzeit. Gezählt wird je Zufahrt, nicht je Phase: die gegenüberliegende Zufahrt
fährt gleichzeitig ab, ihre Abfahrten sind keine Fahrzeugfolge.

**4. Ein Magnetsensor meldet Anwesenheit, nicht Durchfahrt.** Deshalb ist das **Freiwerden**
der Haltelinie das Ereignis, an dem `Controller.crossing` eine Überfahrt erkennt.

**5. Aus dem Dunkeln kommt immer Allrot.** `Controller.restart` setzt den Automaten zurück.
Nach dem Einschalten und nach dem Notzustand darf nie unmittelbar eine Freigabe folgen.
Ausgeschaltet bleibt die Kreuzung dunkel, auch beim Start des Dienstes, beim Notschalter und
beim Beenden.

**6. Die Anzeige hängt als Beobachter dran.** `control.py` kennt kein Display; `main.py` holt
sich jeden Takt einen Abtastwert und gibt ihn an `display.Screen`. Gezeichnet wird nur, was
sich geändert hat. Der Abtastwert enthält die Signalbilder, die wirklich an den Lampen
stehen, nicht die des Automaten. Fällt die Anzeige aus, fängt `main.draw` den Fehler,
schreibt ihn ins Journal und steuert ohne Anzeige weiter.

**7. Die Schnittstelle ist ein zweiter Satz Schalter.** `api.py` ruft dieselbe Funktion wie
eine Flanke am Kippschalter. Sie hört auf einem Unix-Socket, nicht auf einem Port.

**8. Was jemand ändert, steht in der Konfiguration.** Pins, Pixelzuordnung, Zeiten. Den
SPI-Takt ändert niemand, er steht fest in `hardware.py`.
`config.validate` weist doppelte Pins, Pins auf SPI-Leitungen, Anzeige und Lampen am selben
SPI-Gerät, unbekannte Schlüssel und Werte außerhalb ihres Bereichs ab. Die Prüfung auf doppelte Pins kam dazu, nachdem zwei
Sensoren auf demselben Pin lagen.

**9. Ein Lock ordnet die Threads.** Flanken kommen aus dem Thread von `gpiozero`, Befehle aus
dem Thread der Schnittstelle, der Takt aus der Hauptschleife. Jede öffentliche Methode des
`Controller` hält dasselbe `RLock`, damit nie zwei Threads gleichzeitig an die Lampen
schreiben. Die Methoden sind kurz, die Hauptschleife wartet höchstens Mikrosekunden.

## Lesepfad

1. `ampel/signal.py` — Signalbilder und die Konfliktmatrix, kein Zustand
2. `ampel/phase.py` — der Automat
3. `ampel/rule.py` — die Regel, elf Zeilen
4. `ampel/control.py` — `step` verbindet alles
5. `ampel/driver/ws2812.py` — wie aus drei Wahrheitswerten ein WS2812-Frame wird

Wer nur fünf Minuten hat, liest `Controller.step` und `Following.target`.

## Fragen, die kommen

| Frage | Antwort im Code |
|---|---|
| Können zwei kreuzende Richtungen gleichzeitig grün werden? | `signal.check`, geprüft in `tests/test_signal.py` |
| Was passiert bei einem Fehler? | `Controller.enter_fault`, alles blinkt gelb |
| Wann gilt ein Fahrzeug als überfahren? | `Controller.crossing`, die Haltelinie wird wieder frei |
| Warum acht Pixel je Ampel, aber nur sechs genutzt? | Ein WS2812 ist ein RGB-Pixel; je zwei sitzen hinter einem der drei Fenster |
| Trägt der Pi die Lampen? | Nie mehr als zwölf Pixel leuchten, siehe `docs/hardware/pinout.md` |

## Tests

Sieben Dateien in `ampel/tests/`, 54 Tests: Konfliktmatrix, Signalfolge, vollständige
Phasenfolge, jedes geschriebene Muster über zwei Minuten, die Regel mit dichtem und
vereinzeltem Verkehr, beide Schalter samt Start im ausgeschalteten Zustand, geordnetes
Beenden, das WS2812-Frame zurückdekodiert, das Kreuz-Layout und die Zeichenreihenfolge der
Segmente, die Konfigurationsprüfung, der Zustand der Schnittstelle im Notzustand.

```
make test
```
