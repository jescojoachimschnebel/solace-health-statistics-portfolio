# Wie aus Besuchsdaten eine Empfehlung wurde

[Zur Projektübersicht](README.md) · [Vier Terminarten als CSV](terminarten.csv) · [Nachrechnung in Python](pruefung.py)

## 1 · Welche Zeilen zählen?

Ich habe die 14 Spalten in `solace_visits.csv` auf Datentypen, fehlende Werte, identische Zeilen und auffällige Werte geprüft. Die 1.209 Zeilen umfassen vier Standorte. Ich behielt den Originalbestand für den Abgleich der Kursergebnisse. In einer zweiten Fassung entfernte ich neun exakte Kopien. Ein erneuter Besuch derselben Person bleibt ein eigener Vorgang.

Das ist für die Interpretation wichtig. Mehrere Besuche einer Person können zusammenhängen. Die klassische Testrechnung behandelt die Zeilen als unabhängig. Die Intervalle und p-Werte sind unter dieser Annahme zu lesen.

## 2 · Wo können Durchschnittswerte täuschen?

Bei den Kosten ziehen einzelne hohe Beträge den Durchschnitt nach oben. Der Median von 157,04 im Original beschreibt einen typischen Besuch. Für eine Budgethochrechnung würde ich den Mittelwert mit der erwarteten Besuchszahl multiplizieren.

Nach der Bereinigung fehlen 123 von 1.200 Zufriedenheitswerten (10,25 %). Bei dringenden Terminen fehlen 74 von 233 (31,76 %). Die Antwortenden können daher ein anderes Bild vermitteln als alle Patienten. Ich habe fehlende Bewertungen weder auf null gesetzt noch durch den Mittelwert ersetzt.

## 3 · Welche Zusammenhänge halten einer Gegenprobe stand?

Für Wartezeit und Zufriedenheit verglich ich auf denselben 1.086 vollständigen Originalpaaren Pearson (−0,379) und Spearman (−0,397). Beide Verfahren zeigen dieselbe Richtung. Die Rangkorrelation reagiert weniger auf die Abstände extremer Werte. Unterschiede zwischen Standorten und Terminarten bleiben mögliche Erklärungen.

| Terminart | Erschienen | Ausfälle | Anteil |
|---|---:|---:|---:|
| Checkup | 449 | 45 | 9,11 % |
| Follow-up | 316 | 35 | 9,97 % |
| Specialist | 120 | 9 | 6,98 % |
| Urgent | 195 | 40 | 17,02 % |

Unter Unabhängigkeit wären bei 235 dringenden Terminen rund 25 Ausfälle zu erwarten. Beobachtet wurden 40. Der Chi-Quadrat-Test untersucht die gesamte Tabelle. Cramérs V von 0,105 begrenzt die praktische Aussagekraft der Terminart allein.

**Nachrechnen** · Im Projektverzeichnis `python pruefung.py` ausführen. Das ergänzende Skript rechnet aus den vier aggregierten Zeilen die Raten, erwarteten Häufigkeiten, Teststatistik, p-Wert und Effektstärke nach. Es benötigt keine Patientendaten.

## 4 · Was kann die Klinikleitung entscheiden?

Den Schwellenwert von 15 Minuten prüfte ich für Downtown einseitig. Der Mittelwert von 12,18 Minuten liegt darunter. Eine Zusage für jeden einzelnen Besuch lässt sich daraus nicht ableiten. Für einen Serviceindikator würde ich zusätzlich den Anteil der Besuche über 15 Minuten ausweisen.

Für die zwei Standorte verglich ich die Mittelwerte mit einem Welch-Test, der unterschiedliche Varianzen zulässt. Die Differenz von 8,54 Minuten ist betrieblich greifbarer als der p-Wert. Vor einer Personalentscheidung würde ich Wartezeiten nach Tageszeit und Terminart aufteilen und klären, wie positive Wartezeiten bei ausgefallenen Terminen entstehen.

## 5 · Wie sich die SMS-Wirkung prüfen ließe

| Risiko im ursprünglichen Entwurf | Änderung im Versuchsplan |
|---|---|
| SMS nur an einem Standort | Innerhalb jedes Standorts Personen zufällig den Gruppen zuweisen |
| Unterschiedliche Monate | Beide Gruppen zeitgleich beobachten |
| Mehrere Kontakte pro Person | Zuteilung bei Folgeterminen beibehalten, Abhängigkeit bei der Auswertung beachten |
| Zusätzliche Anrufe und E-Mails | Begleitmaßnahmen für beide Gruppen gleich halten |
| Unklare Erfolgskriterien | Ausfallquote, Absageregel, relevante Mindestwirkung, Fallzahl und Laufzeit vorab festlegen |

Mein Vorschlag für die Berichterstattung ist die Differenz der Ausfallquoten in Prozentpunkten mit Konfidenzintervall. Die vorliegenden Besuchsdaten liefern keine gemessene Wirkung einer SMS.
