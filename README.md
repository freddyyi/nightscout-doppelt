# Nightscout mit doppelter BZ-Anzeige und Nährwerten

Eigenes Image von Nightscout (`nightscout/cgm-remote-monitor`, Zweig `dev`) mit zwei Ergänzungen. Beide ändern nur die Anzeige, keine gespeicherten Daten, Alarme oder Berechnungen.

## 1. mg/dL und mmol/L zugleich

Mit `DUAL_UNITS=true` steht unter dem großen Wert der Wert in der anderen Einheit, z. B. `112` und darunter `6.2 mmol/L`. Beim Antippen eines Punkts in der Kurve steht der zweite Wert in Klammern. Ohne die Einstellung verhält sich Nightscout wie bisher.

## 2. Nährwerte bei Mahlzeiten

- Am Punkt in der Kurve: `45 KH / 20 E / 15 F`. Mahlzeiten nur mit Kohlenhydraten behalten `45 g`.
- Beim Antippen einer Mahlzeit: zusätzlich `Energie: 520 kcal (2176 kJ)`.
- Im Bericht „Tag für Tag“: Energie je Tag und im Durchschnitt.

kcal und kJ kommen von AAPS (Felder `kcal` und `kj`). Fehlt einer der beiden Werte, wird er umgerechnet (1 kcal = 4,184 kJ). Aus Kohlenhydraten, Eiweiß und Fett wird nichts geschätzt.

## Aufbau

| Datei | Inhalt |
| --- | --- |
| `patches/nightscout-doppelt.patch` | Änderungen am Code, mit Tests |
| `uebersetzungen.json` | deutsche Texte |
| `werkzeuge/uebersetzungen.py` | trägt die Texte beim Bau ein |
| `.github/workflows/image.yml` | baut und testet das Image |

Das Image heißt `ghcr.io/<github-name>/nightscout-doppelt:<version>-<commit>`.

## Neuer Nightscout-Stand

Der Patch gilt für einen festen Commit (`basis.txt`). Für einen neueren Stand von `dev` beim Start des Workflows den neuen Commit eintragen. Passt der Patch nicht mehr, bricht der Bau mit einer Meldung ab, und der Patch muss angepasst werden.
