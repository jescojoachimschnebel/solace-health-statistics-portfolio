# 07 · Solace Health Clinics | Statistik und SMS-A/B-Testing

Masterschool-Projekt „Statistical Thinking From EDA to Inference“ · Modul Statistics & A/B Testing · **94 von 100 Punkten**

Die Fallstudie prüft die Qualität von Besuchsdaten aus vier Klinikstandorten, untersucht das 15-Minuten-Wartezeitversprechen von Downtown und bewertet einen geplanten SMS-Test zur Senkung der No-Show-Rate.

![Mittlere Wartezeit von 12,18 Minuten in Downtown und 20,72 Minuten in Riverside](wartezeiten.svg)

**Meine Empfehlung an die Klinikleitung**  
Downtown erreicht das 15-Minuten-Ziel im Mittel. In Riverside würde ich die Abläufe nach Terminart und Tageszeit untersuchen. Für SMS-Erinnerungen habe ich einen kontrollierten Versuch entworfen. Ob sie Ausfälle reduzieren, muss dieser Versuch erst zeigen.

[Methoden und Entscheidungen](Methodik.md) · [Aggregierte Daten](terminarten.csv) · [Python-Nachrechnung](pruefung.py)

## Ergebnisse im Überblick

| Fragestellung | Ergebnis | Einordnung |
| --- | --- | --- |
| Wie viele Besuche bleiben nach der Bereinigung? | 1.200 Besuche aus 1.209 Originalzeilen | Neun exakte Kopien entfernt. Mehrere Besuche derselben Person bleiben erhalten. |
| Wie stark hängt Wartezeit mit Zufriedenheit zusammen? | Pearson r = −0,379 bei 1.086 vollständigen Wertepaaren | Moderater negativer Zusammenhang im Originalbestand. |
| Hängen Terminart und Nichterscheinen zusammen? | Chi-Quadrat-p = 0,004158, Cramérs V = 0,105 | Statistisch nachweisbarer, schwacher Zusammenhang im Originalbestand. |
| Liegt Downtown im Mittel unter 15 Minuten? | 12,18 Min. bei n = 430, 95%-KI 11,41–12,95 Min. | Der Ein-Stichproben-t-Test stützt die Unterschreitung im Mittel. |
| Wie groß ist der Abstand zwischen Riverside und Downtown? | 20,72 gegenüber 12,18 Min. | Differenz +8,54 Min., 95%-KI +7,30 bis +9,78 Min., Welch-p ≈ 1,55 × 10⁻³⁶, Cohen’s d = 1,03. |

## Datenqualität und Analysevorgehen

- **Daten prüfen.** Das Python-Notebook untersucht 14 Spalten auf Duplikate, fehlende Werte, Datentypen und auffällige Beobachtungen. Ausreißer werden anhand des Interquartilsabstands markiert und fachlich beurteilt.
- **Fehlwerte einordnen.** Nach der Duplikatbereinigung fehlen 123 Zufriedenheitsbewertungen. Bei dringenden Terminen fehlen rund 32 %. Das schränkt die Aussagekraft von Zufriedenheitsvergleichen ein.
- **Kennzahlen begründen.** Die Besuchskosten sind rechtsschief. Der Median beträgt im bereinigten Bestand 157,285 Datensatzeinheiten und beschreibt die typischen Kosten. Die Gesamtkosten sinken durch die Duplikatbereinigung von 230.592,57 auf 229.000,58 Datensatzeinheiten.
- **Tests nachvollziehbar durchführen.** Pearson und Spearman beschreiben den Zusammenhang zwischen Wartezeit und Zufriedenheit. Ein Chi-Quadrat-Test prüft den Zusammenhang zwischen Terminart und No-Show. Die beiden Wartezeittests reproduzieren die Kursauswertung auf dem Originalbestand. Der Standortvergleich verwendet einen zweiseitigen Welch-t-Test mit 430 Beobachtungen in Downtown und 290 in Riverside.

Die Wartezeittests beziehen sich auf die gespeicherten Werte. Bei allen 129 ursprünglich als No-Show markierten Terminen ist eine positive Wartezeit erfasst. Deren Bedeutung sowie der Einfluss wiederholter Besuche und doppelter Zeilen begrenzen die Aussagekraft. Der Standortvergleich lässt die Ursache des Unterschieds offen.

## SMS-A/B-Test und Versuchsplanung

Im ursprünglichen Entwurf war die SMS-Gruppe mit Riverside verknüpft. Unterschiedliche Vergleichsmonate sowie zusätzliche Anrufe und E-Mails erschwerten die Zuordnung eines möglichen Effekts zur SMS. Auch eine verbindliche Erfolgskennzahl und eine begründete Fallzahl fehlten.

Der überarbeitete Entwurf sieht eine zufällige Zuteilung pro Person innerhalb beider Standorte vor. SMS- und Kontrollgruppe laufen gleichzeitig. Bei wiederholten Besuchen bleibt die Gruppenzuordnung einer Person gleich. Vor dem Start werden die No-Show-Rate als primäre Kennzahl, der Umgang mit Absagen, ein praktisch relevanter Mindestunterschied, die Fallzahl und die Laufzeit festgelegt. Dieser Projektteil dokumentiert die Versuchsplanung. Eine gemessene SMS-Wirkung steht aus.

## Projektdokumentation

| Datei | Inhalt |
| --- | --- |
| [Präsentation (PDF)](https://drive.google.com/file/d/1U3wJgzlXKNtq7bE5TuV76VzSRmAb1fY2/view) | Diagramme zu Fehlwerten, Wartezeiten, Kosten und zum Konfidenzintervall des Standortvergleichs. |
| [Projektbericht (PDF)](https://drive.google.com/file/d/1PxhIQO6UJZUAAlZv7rKTjSVzNUOiJU5h/view) | Vier Checkpoints mit Rechenwerten, Annahmen und Grenzen der Auswertung. |
| [Zusammenfassung für die Betriebsleitung (PDF)](https://drive.google.com/file/d/1G9IU4Oo4qIK6HBDuTCc3CwNmsLzvTlZy/view) | Betriebliche Einordnung der Wartezeitbefunde und Empfehlung zum SMS-Test. |


## Abgrenzung zur Folgearbeit

Hier untersuche ich statistische Zusammenhänge und plane einen Versuch. Im [Projekt 10 zu Machine Learning](https://github.com/jescojoachimschnebel/jescojoachimschnebel/tree/main/projekte/solace-machine-learning) prüfe ich an separaten Daten, wie gut Modelle Wartezeiten und Ausfälle vorhersagen.

## Autor

Jesco-Joachim Schnebel  
Data Analytics | Explorative Datenanalyse | Statistik und A/B-Testing
