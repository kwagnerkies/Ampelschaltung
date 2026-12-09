# Ampelschaltung

Adaptive Ampelsteuerung für eine Modellkreuzung mit vier Zufahrten auf einem Raspberry Pi 2 B
oder Pi 3. Vier WS2812-Sticks zeigen die deutsche Signalfolge, ein Hall-Sensor je Haltelinie
erkennt Fahrzeuge, dicht folgende Fahrzeuge verlängern die Freigabe. Ein TFT zeigt die
Grünzeiten, zwei Kippschalter schalten Anlage und Notzustand.

Python 3.11, Standardbibliothek plus `python3-gpiozero`.

```
make test       Tests
make validate   Konfiguration prüfen
make run        im Vordergrund starten
make install    Tests, dann auf dem Pi installieren
make deploy PI=pi@raspberrypi.local
```

Bedienung im Betrieb mit `ampelctl status`, `ampelctl an|aus`, `ampelctl not an|aus`.

## Dokumentation

- `docs/projektziel.md`: Ziel, Umfang, Abnahmekriterien
- `docs/architektur.md`: Lesepfad durch den Code
- `docs/aufbau.md`: Installation und Inbetriebnahme
- `docs/vorfuehrung.md`: Ablauf der Vorführung
- `docs/hardware/`: Pinbelegung, Schaltplan, Bauplan, Bestellliste
- `plan.md`: Projektplan mit Arbeitspaketen

## Abgabe

Im Ordner `Abgabe/` liegen nur die Word-Dateien. Gebaut werden sie aus diesen Quellen:

- `docs/qualitaetssicherung.md`: QS-Planung, Soll-Konzept, Soll-Ist-Vergleich
- `docs/wochendoku.md`: Wochendoku mit Fehlschlägen
- `docs/anhang.md`: Codeausschnitte, auf die Wochendoku und QS verweisen
