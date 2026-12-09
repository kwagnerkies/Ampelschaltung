# Ablauf der Vorführung

Rund zwölf Minuten, vier Abschnitte. Jeder Abschnitt zeigt genau eine Eigenschaft der
Steuerung.

## Vorbereitung am Tag davor

- `make install` laufen lassen, das führt vorher die Tests aus, danach `sudo reboot`, damit
  SPI wirkt.
- Selbsttest fahren, alle zwölf Lampen, alle vier Sensoren und beide Schalter einmal auslösen.
- Mindestens zwölf Modellautos bereitlegen, alle mit gleich gepoltem Magneten.
- Ersatz mitnehmen: Netzteil, zweite SD-Karte, Ersatz-Stick, Ersatz-A3144 und ein zweites Modellauto.

## Vorbereitung am Tag selbst

```
ssh pi@raspberrypi.local
systemctl status ampel
journalctl -u ampel -n 20
```

Hauptschalter kurz aus und wieder an. Die Kreuzung beginnt damit frisch bei Allrot, und du hast
zugleich gezeigt, dass der Schalter die Anlage wirklich schaltet.

## Abschnitt 1, die Anlage läuft, etwa zwei Minuten

Hauptschalter geschlossen. Die Kreuzung beginnt mit Allrot und läuft dann die deutsche
Signalfolge: Rot, Rot mit Gelb, Grün, Gelb, Rot. Ohne Verkehr bekommt jede Richtung die
Grundzeit von fünf Sekunden.

Einmal ausschalten und wieder einschalten: alle Lichter gehen aus, und beim Einschalten steht
zuerst wieder Allrot da. Dazu der Satz, der die Sicherheitsüberlegung zeigt: aus dem dunklen
Zustand darf nie unmittelbar eine Freigabe folgen, sonst fährt jemand in eine Kreuzung, die
eben noch tot war.

## Abschnitt 2, die Regelung, etwa drei Minuten

Fahrzeuge nur auf Nord und Süd schieben, Ost und West leer lassen. Sichtbar wird:

- Die belastete Richtung bekommt längeres Grün, weil dort Fahrzeug auf Fahrzeug folgt.
- Die leere Richtung behält ihre Grundzeit von fünf Sekunden.
- Die Höchstgrünzeit von zwanzig Sekunden begrenzt, wie lange die andere Richtung wartet.

## Abschnitt 3, die Regel am Display, etwa zwei Minuten

Jetzt auf das Display zeigen. Dort stehen die vier Grünzeiten im Kreuz, in der Farbe des
jeweiligen Signalbildes.

Ein einzelnes Auto über die Haltelinie schieben: nichts passiert, die Zahl bleibt bei der
Grundzeit. Dann zwei Autos dicht hintereinander: die Zahl der freigegebenen Richtung springt
um drei Sekunden hoch. Noch eines hinterher, und sie springt wieder.

Das ist die ganze Regel, und sie ist in einem Satz erklärt: zwei Fahrzeuge kurz hintereinander
bedeuten, dass noch mehr kommt, also bekommt diese Richtung mehr Zeit. Bei der Höchstgrünzeit
ist Schluss, sonst wartet die andere Richtung zu lange.

## Abschnitt 4, Notzustand, etwa zwei Minuten

Notschalter umlegen. Die vier gelben Lampen blinken im Sekundentakt, der Phasenablauf steht.
Das ist das Bild, das jeder von einer gestörten Ampel kennt: Anlage außer Betrieb, jeder
fährt auf Sicht.

Derselbe Zustand entsteht von allein, wenn die Sicherheitsprüfung zwei kreuzende Freigaben
abweisen müsste. `ampelctl status` zeigt dann die Phase `Stoerung`.

Notschalter zurücklegen: die Anlage beginnt wieder bei Allrot und läuft von dort die normale
Folge. Aus dem Blinken darf nie unmittelbar eine Freigabe folgen.

## Fragen, die kommen

- Warum zählt ihr je Zufahrt und nicht je Phase? Nord und Süd fahren gleichzeitig ab. Wer
  beide zusammen zählt, hält jede symmetrische Last fälschlich für dichten Verkehr.
- Warum sind die Zwischenzeiten fest? Gelb, Allrot und RotGelb sind Sicherheit, keine
  Stellgröße. Keine Strategie darf sie anfassen.
- Was passiert bei einem Fehler? Die Sicherheitsprüfung sitzt unmittelbar vor der Ausgabe.
  Schlägt sie an, blinkt alles gelb, bis jemand den Notschalter zurücklegt oder die Anlage
  aus und wieder an schaltet.
- Reicht der Strom für zwölf Lampen? Es leuchten nie mehr als zwölf Pixel gleichzeitig, bei
  Helligkeit 60 von 255 sind das etwa 50 mA aus der 5-V-Schiene.

## Wenn die Hardware streikt

Ohne Sensoren läuft die Anlage weiter: jede Richtung bekommt dann die Grundzeit von fünf
Sekunden, die Signalfolge bleibt korrekt. Fällt eine einzelne Zufahrt aus, fällt nur deren
Verlängerung weg.

Bleibt gar nichts übrig, bleibt der Notschalter: die Anlage blinkt gelb, und du erklärst die
Regelung am Code und am Pinplan.
