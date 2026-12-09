# Projektzielblatt

## Thema

Adaptive Ampelsteuerung als Modellkreuzung. Ein cyberphysisches System auf einem Raspberry Pi,
das den Verkehr auf einer Modellkreuzung misst und die Grünzeiten daraus ableitet.

## Ziel

Eine physische Kreuzung mit vier Zufahrten steuert sich selbst: sie erkennt Fahrzeuge, gibt
der stärker befahrenen Richtung mehr Grün und zeigt ihre Entscheidung auf einem Display an.
Zwei Schalter machen die Anlage bedienbar, eine Sicherheitsprüfung verhindert unzulässige
Signalbilder.

## Funktionsumfang

**Signalgebung.** Vier Ampelköpfe mit je einem WS2812-Stick, deutsche Signalfolge Rot, Rot mit Gelb,
Grün, Gelb, Rot. Zwei Freigabephasen: Nord mit Süd, danach Ost mit West. Zwischenzeiten
fest: Gelb 3 s, Allrot 2 s, Rot mit Gelb 1 s.

**Erkennung.** Je Zufahrt ein Hall-Sensor A3144 an der Haltelinie, ausgelöst durch einen
Magneten im Modellauto. Verlässt das Fahrzeug die Linie wieder, hat es die Kreuzung
überfahren.

**Adaptive Regelung.** Jede Freigabe beginnt mit 5 s Grundzeit. Fährt ein Fahrzeug innerhalb
von 2 s hinter seinem Vorgänger über dieselbe Haltelinie, verlängert das die Freigabe um
3 s. Zwei dicht aufeinander folgende Fahrzeuge sind die erste Verlängerung, jedes weitere
eine weitere. Bei 20 s ist Schluss, damit die andere Richtung nicht verhungert.

**Anzeige.** Ein 2,4-Zoll-TFT zeigt die vier Grünzeiten im Kreuz, jede in der Farbe ihres
Signalbildes. Die freigegebene Richtung zählt ihre Restzeit herunter und springt bei jedem
dicht folgenden Fahrzeug nach oben, die wartende zeigt ihre Grundzeit.

**Bedienung.** Hauptschalter: aus sind alle Lichter dunkel, an beginnt die Anlage bei Allrot.
Notschalter: alle mittleren Lampen blinken im Sekundentakt gelb, zurückgelegt beginnt die
Anlage wieder bei Allrot.

**Bedienung über die Kommandozeile.** Das Werkzeug `ampelctl` zeigt den Zustand an und
schaltet die Anlage, über einen lokalen Socket ohne Netzwerkport. Es schickt dieselben
Flanken wie die beiden Kippschalter.

**Sicherheit.** Eine Konfliktmatrix prüft jedes Signalbild unmittelbar vor der Ausgabe an die
Hardware; kein Weg führt daran vorbei. Zusätzlich wird die Signalfolge geprüft, sodass von
Grün nur Gelb folgen kann. Schlägt die Prüfung an, geht die Anlage in den Notzustand mit
gelbem Blinken und bleibt dort, bis jemand den Notschalter umlegt und zurücklegt oder die
Anlage aus und wieder an schaltet.

## Abgrenzung

Nicht Teil des Projekts: Fußsgängeranforderung, Abbiegespuren, Messung und statistische
Auswertung von Wartezeiten, Lernen eines Tagesprofils, Fernsteuerung oder Netzwerkanbindung.

## Hardware

- Raspberry Pi 2 B oder Pi 3, Raspberry Pi OS Lite
- 4 gedruckte Ampeln nach dem Modell 864750 von Mofantastico, je ein WS2812-Stick mit acht
  Pixeln dahinter, durchgeschleift an SPI0; genutzt werden je zwei Pixel für rot, gelb und grün
- 4 Hall-Sensoren A3144 an 5 V, Ausgang gegen Masse am internen Pull-up
- 2 Kippschalter für Betrieb und Notzustand
- 1 TFT mit ILI9341 über SPI
- Kreuzungsplatte, Ampelmasten und Modellautos aus dem 3D-Drucker

## Software

Python 3.11, Standardbibliothek plus `gpiozero` für die sieben GPIO-Leitungen (vier
Sensoren, zwei Schalter, DC der Anzeige). SPI, das
WS2812-Bitmuster und der Displaycontroller sind selbst geschrieben. Der gesamte Regelkreis ist
ohne Kreuzung testbar, weil Zeit und Ausgabe übergeben werden statt fest verdrahtet zu sein.

Umfang rund 1000 Zeilen Programmcode und 400 Zeilen Tests. Die Anlage läuft als systemd-Dienst
und startet nach einem Stromausfall selbständig.

## Abnahmekriterien

1. Nach dem Einschalten läuft die Kreuzung dauerhaft die deutsche Signalfolge, ohne Eingriff.
2. Zwei dicht hintereinander geschobene Modellautos verlängern die Freigabe sichtbar um drei
   Sekunden, und die Zahl auf dem Display springt mit.
3. Vereinzelte Fahrzeuge verlängern nicht; die Freigabe bleibt bei der Grundzeit.
4. Der Notschalter lässt alle mittleren Lampen gelb blinken und hält den Ablauf an;
   zurückgelegt beginnt die Anlage bei Allrot.
5. Zu keinem Zeitpunkt zeigen kreuzende Richtungen gleichzeitig eine Freigabe.
6. Der Pi steuert nach einem Kaltstart ohne Tastatur und ohne Bildschirm selbständig.

## Nachweis

Kriterien 1 bis 5 werden an der Kreuzung vorgeführt und sind zusätzlich durch 54 Tests
abgedeckt, die den Regelkreis mit übergebener Zeit und einer Attrappe der Lampen durchfahren.
Kriterium 6 wird nicht eigens geprüft: die Anlage ist als systemd-Dienst eingerichtet und
startet mit dem Pi.
