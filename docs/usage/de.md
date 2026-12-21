# Nature Review Pro · Vom simulierten Gutachten zur Prüfung der Überarbeitung

[Anleitung](../../USAGE.md) · [v1.0.0 ZIP](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip) · [Offline-Anleitung](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0-guide.html)

[简体中文](zh-CN.md) · [繁體中文](zh-TW.md) · [English](en.md) · [日本語](ja.md) · [한국어](ko.md) · [Español](es.md) · [Français](fr.md) · **Deutsch** · [Português (Brasil)](pt-BR.md)

Probieren Sie den Ablauf zuerst mit einem erfundenen Satz aus. Abschnitt 1 und 2 erklären die Einrichtung und die benötigten Unterlagen. Liegt bereits ein Schreiben der Redaktion vor, beginnen Sie mit Abschnitt 6. Jede Vorlage lässt sich mit den passenden Anhängen einzeln verwenden.


[01 Erster Test](#install) · [02 Unterlagen](#prepare) · [03 Begutachtung](#review) · [04 Gezielte Prüfung](#checks) · [05 Bericht lesen](#report) · [06 Antwort und Prüfung](#response) · [07 Skripte](#scripts) · [08 Fehlerbehebung](#help)

<details>
<summary>Vorlagen · 01–12</summary>

- [01 Einen Satz aus dem Abstract prüfen](#p01)
- [02 Originalarbeit](#p02)
- [03 Narrative Übersichtsarbeit](#p03)
- [04 Systematische Übersicht oder Metaanalyse](#p04)
- [05 Nenner und Einheiten](#p05)
- [06 Abbildung und Legende](#p06)
- [07 Aussagen und Quellen](#p07)
- [08 Eine einzige Leseperspektive](#p08)
- [09 Nur vereinbarte Änderungen umsetzen](#p09)
- [10 Punkt für Punkt antworten](#p10)
- [11 Zusagen nachprüfen](#p11)
- [12 Anschreiben und interne Notizen trennen](#p12)

</details>

<a name="install"></a>

## 01　Installation und erster Test

1. Laden Sie die [ZIP-Datei für v1.0.0](https://github.com/CHENHANGCN/nature-review-pro/releases/download/v1.0.0/nature-review-pro-v1.0.0.zip) herunter und entpacken Sie den vollständigen Ordner `nature-review-pro`. Wählen Sie laut [Codex-Anleitung für Skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) einen persönlichen oder einen projektbezogenen Speicherort.
   - Windows　`%USERPROFILE%\.agents\skills\nature-review-pro\SKILL.md`
   - macOS / Linux　`~/.agents/skills/nature-review-pro/SKILL.md`
   - Projektverzeichnis　`.agents/skills/nature-review-pro/SKILL.md`
2. `SKILL.md` muss neben den Ordnern `agents`, `references` und `scripts` liegen. Erkennt Codex bereits eine Kopie in `~/.codex/skills` oder `$CODEX_HOME/skills`, behalten Sie diese und vermeiden Sie eine zweite Installation.
3. Geben Sie in einem neuen Chat `$nature-review-pro` ein. Fehlt der Eintrag, prüfen Sie, ob zwei gleichnamige Ordner ineinanderliegen, und starten Sie Codex neu. Für den ersten Versuch brauchen Sie weder Anhänge noch Python-Befehle.

<a name="p01"></a>

### 01　Einen Satz aus dem Abstract prüfen

```text
$nature-review-pro Prüfe dieses fiktive Beispiel auf Deutsch und antworte nur im Chat.
Die Studierenden entschieden selbst, ob sie einen Workshop besuchten. Von den
Teilnehmenden gaben 42 von 60 die Aufgabe pünktlich ab, in der anderen Gruppe 30 von
60. Im Abstract steht „The workshop increased on-time submission by 20%.“ Prüfe die
Rechnung und die Kausalaussage. Schlage einen englischen Ersatzsatz vor.
```

**Worauf es ankommt**　Die Anteile betragen 70 % und 50 %. Der absolute Abstand beträgt 20 Prozentpunkte, der relative Unterschied bezogen auf 50 % beträgt 40 %. Motivation könnte sowohl die Teilnahme als auch die pünktliche Abgabe beeinflussen. Aus den beiden Anteilen allein lässt sich kein kausaler Effekt ableiten.

> In this self-selected sample, 42 of 60 attendees (70%) and 30 of 60 nonattendees (50%) submitted on time, a difference of 20 percentage points.

<a name="prepare"></a>

## 02　Aufgabe und Unterlagen auswählen

| Ziel | Unterlagen | Ergebnis |
| --- | --- | --- |
| Einzelne Passage prüfen | Text und zugehörige Tabelle oder Abbildung mit Legende | Eingegrenzte Bewertung und Textvorschlag |
| Vor der Einreichung begutachten | Eine Fassung, Abbildungen, Tabellen, Anhänge und ggf. Zeitschriftenvorgaben | Simulierte Gutachten, Prüfprotokoll und Aufgaben |
| Auf Gutachten antworten | Nummeriertes Schreiben, Original und vorhandene Änderungen | Einzelantworten und Rückfragen an die Autoren |
| Überarbeitung kontrollieren | Schreiben, Original, Neufassung und ggf. Antwortbrief | Stand und Belegstelle je Kommentar |

Benennen Sie Datei und Versionsdatum. Bewahren Sie frühere Kommentare für eine unabhängige Erstlektüre getrennt auf. Verwenden Sie deidentifizierte Unterlagen in einer zugelassenen Umgebung. Unveröffentlichte Manuskripte, Korrespondenz und personenbezogene Daten gehören weder in ein öffentliches Repository noch in Issues. Die Simulation erlaubt keine Vorhersage der redaktionellen Entscheidung.

Sie können Erläuterungen auf Deutsch und Änderungsvorschläge in der Manuskriptsprache anfordern. Für die festen Überschriften der exportierten Berichte bietet v1.0.0 Englisch (`en`) und Chinesisch (`zh`) an.

<a name="review"></a>

## 03　Die Begutachtung an den Artikeltyp anpassen

Üblich sind drei Perspektiven. Sie betreffen Evidenz und Statistik, Originalität und alternative Erklärungen sowie Sprache und Abbildungen. Alle lesen dieselbe Fassung und schließen ihre Gutachten vor der abschließenden Prüfung ab. Übereinstimmung setzt voraus, dass mindestens zwei voneinander getrennte Prüfungen dieselbe Frage unabhängig aufwerfen. Ein gemeinsamer Kontext ist offenzulegen. Auch ein einzelner Hinweis kann entscheidend sein.

<a name="p02"></a>

### 02　Originalarbeit

```text
$nature-review-pro Erstelle vor der Einreichung ein vollständiges simuliertes
Gutachten. Benenne Studiendesign, unabhängige Analyseeinheit und primären Endpunkt.
Prüfe, ob der Hauptvergleich den Schluss trägt. Beschreibe den erhaltenswerten Beitrag
und die wichtigste Einschränkung der Interpretation. Lass das Original unverändert.
Erstelle Word und Markdown mit englischen Überschriften, deutschen Erläuterungen und
Textvorschlägen in der Manuskriptsprache.
```

<a name="p03"></a>

### 03　Narrative Übersichtsarbeit

```text
$nature-review-pro Wähle einen Absatz, der Unterschiede zwischen Studien erklärt, und
einen, der nur Literatur aufzählt. Suche nach einem direkten Beleg und einem
Gegenbeispiel für die zentrale These. Beschreibe gegebenenfalls die Grenzen der Suche.
Schlage eine Gliederung vor, in der negative Ergebnisse erhalten bleiben.
```

<a name="p04"></a>

### 04　Systematische Übersicht oder Metaanalyse

```text
$nature-review-pro Vergleiche Protokoll, Flussdiagramm der Studienauswahl,
Studientabelle und Forest-Plot. Prüfe Fallzahlen, überlappende Kohorten,
Effektrichtung und Erklärung der Heterogenität. Trenne nachrechenbare Ergebnisse von
Fragen, die weitere Daten oder eine neue Analyse erfordern.
```

<a name="checks"></a>

## 04　Einzelne Fragen gezielt prüfen

<a name="p05"></a>

### 05　Nenner und Einheiten

```text
$nature-review-pro Gleiche die zentralen Werte in Abstract, Ergebnissen und Tabelle 1
ab. Zeige Ausgangswert, Zähler, Nenner, Rechnung, Rundung und Einheit. Unterscheide
Personen von Beobachtungen. Prüfe bei wechselnden Nennern zuerst fehlende Daten und
Nachbeobachtungszeitpunkte.
```

<a name="p06"></a>

### 06　Abbildung und Legende

```text
$nature-review-pro Betrachte zunächst nur Abbildung 2 und die Legende. Was lässt sich
unmittelbar ablesen? Gleiche dann Achsen, Einheiten, Gruppen, Zeitnullpunkt,
Fehlerbalken und Pfeile mit Methoden und Haupttext ab. Trenne nötige grafische
Änderungen von Korrekturen der Legende und formuliere eine neue Legende.
```

<a name="p07"></a>

### 07　Aussagen und Quellen

```text
$nature-review-pro Wähle die drei für die Schlussfolgerung wichtigsten Quellen aus.
Prüfe Population, Vergleich, Endpunkt und Einschränkungen zuerst anhand der
mitgelieferten Volltexte. Nutze für erlaubte Recherchen nur öffentliche Kennungen oder
unbedenkliche Suchbegriffe. Gib an, ob Volltext, Abstract oder bibliografische Angaben
vorlagen, und formuliere die jeweils belegbare Aussage.
```

<a name="p08"></a>

### 08　Eine einzige Leseperspektive

```text
$nature-review-pro Lies nur Titel, Abstract und Schluss aus Sicht eines fachfremden
Publikums. Nenne den missverständlichsten Satz, erkläre die mögliche Auswirkung auf
die Kernaussage und schlage im Chat eine minimale Änderung vor. Bleibe bei dieser
Perspektive.
```

<a name="report"></a>

## 05　Vom Bericht zur Änderung

Lesen Sie zuerst Gesamturteil und wichtigste Maßnahme. Im [Mustergutachten](../examples/review-report.md) bezeichnet `R1-M1` einen Hauptpunkt des ersten Gutachtens. Ein kleines `m` steht für einen Nebenpunkt. `A1` dokumentiert die Rechnung, `A2` bestätigt das Formulierungsproblem. `T1` bündelt `R1-M1` und `A2` in einer Aufgabe.

| Kürzel | Bedeutung und nächster Schritt |
| --- | --- |
| `P0` | Ein Hindernis für die Kernaussage beseitigen oder den Schluss eingrenzen. |
| `P1` | Eine wesentliche Interpretation korrigieren. Ein Satz kann genügen. |
| `P2` | Ein örtlich begrenztes Sprach-, Beschriftungs- oder Layoutproblem beheben. |
| `checked / confirmed` | Übereinstimmung mit der Quelle bzw. bestätigtes Problem. |
| `uncertain / missing` | Mehrdeutige Evidenz bzw. fehlendes Material. Grund angeben. |

`pending` steht für offene Arbeit, `drafted` für einen Entwurf. Bei `check`, `partial` und `deferred` geben Sie an, was noch zu klären, abzuschließen oder später wieder aufzunehmen ist. `verified` braucht einen Beleg in der Neufassung, `retained` einen Grund für das Beibehalten des Textes.

<a name="p09"></a>

### 09　Nur vereinbarte Änderungen umsetzen

```text
$nature-review-pro Halte die Gutachten unverändert fest und setze nur die vereinbarte
Aufgabe T1 in einer neuen Kopie um. Prüfe Abstract, Haupttext, Schluss und Abbildungen
auf Konsistenz. Zeige Fundstelle, alte und neue Fassung. Lass Punkte offen, die neue
Daten oder eine Entscheidung der Autoren erfordern.
```

<a name="response"></a>

## 06　Gutachten beantworten und Änderungen kontrollieren

Üben Sie Schritt 10 mit dem [fiktiven Schreiben](../examples/comments.md) und dem [Original](../examples/original.md). Ergänzen Sie für Schritt 11 die [Neufassung](../examples/revised.md). Halten Sie echte Korrespondenz getrennt und bewahren Sie die Zuordnung zu Redaktion, Gutachtern, Runde und Nummerierung.

<a name="p10"></a>

### 10　Punkt für Punkt antworten

```text
$nature-review-pro Entwirf eine Antwort in der Sprache des Schreibens. Behalte
Reihenfolge und Nummerierung bei und beantworte alle Teilfragen. Unterscheide
nachgewiesene Änderungen von Vorhaben. Nenne Fundstellen oder fehlende Belege. Liste
Rückfragen an die Autoren separat auf. Erfinde keine Seiten, Zeilen oder Ergebnisse.
```

<a name="p11"></a>

### 11　Zusagen nachprüfen

```text
$nature-review-pro Vergleiche Schreiben, Original und Neufassung. Markiere jeden Punkt
als erledigt, teilweise erledigt, offen oder klärungsbedürftig. Zitiere verbleibende
Widersprüche mit Fundstelle. Prüfe, ob sich Änderungen im Abstract auch im Schluss und
in den Legenden finden. Beurteile ohne Original nur die aktuelle Fassung.
```

Vergleichen Sie [Antwortentwurf](../examples/response-report.md) und [Prüfbericht](../examples/recheck-report.md). `C1.1` ist erledigt, weil das Abstract nun die Fallzahlen enthält. `C1.2` ist teilweise erledigt, da im Schluss noch „increased“ steht.

<a name="p12"></a>

### 12　Anschreiben und interne Notizen trennen

```text
$nature-review-pro Erstelle in der Sprache des Schreibens eine kurze Nachricht an die
Redaktion und einen Antwortentwurf zu jedem Punkt. Dokumentiere belegte Änderungen und
begründe abweichende Einschätzungen. Führe interne Prioritäten, Aufgaben und offene
Fragen separat für die Autoren auf. Benenne Versandhindernisse. Lass alles unsigniert
und unversendet.
```

<a name="scripts"></a>

## 07　Optionale Übung mit den Berichtsskripten

Für die normale Nutzung genügt der Chat. Zum Nachvollziehen der Beispiele entpacken Sie den [Quellcode von main](https://github.com/CHENHANGCN/nature-review-pro/archive/refs/heads/main.zip) und führen die Befehle im Stammverzeichnis aus. `docs/examples` gehört zum Repository und fehlt im Installationsarchiv. Verwenden Sie Python ab 3.9 und bei Bedarf `python3` statt `python`. Die ersten drei Befehle verwenden die Standardbibliothek. Die letzten beiden benötigen `python-docx`.

```shell
python -B scripts/report.py docs/examples/review.json --check
python -B scripts/report.py docs/examples/review.json --md-only --out ../nrp-practice/review.md
python -B scripts/report.py docs/examples/response.json --check
python -B scripts/report.py docs/examples/response.json --out ../nrp-practice/response.docx
python -B scripts/report.py docs/examples/recheck.json --revised docs/examples/revised.md --out ../nrp-practice/recheck.docx
```

Die ersten Schritte validieren die Begutachtung, schreiben Markdown und validieren die Antwort. Die letzten beiden erzeugen jeweils Word und Markdown. Übergeben Sie die tatsächlich gelesene Neufassung mit `--revised`. Das Skript prüft die Datenstruktur sowie Existenz und Größe der Datei. Den Inhalt prüfen Sie selbst. Die Beispiele enthalten `reviews`, daher entfällt `--review`. Bewahren Sie echte Fälle außerhalb des öffentlichen Repositorys auf.

<a name="help"></a>

## 08　Fehler beheben und Versand vorbereiten

- **Word fehlt.** Führen Sie `python -m pip install python-docx` in derselben Umgebung aus oder verwenden Sie `--md-only` mit einem `.md`-Ziel.
- **Die Datei existiert bereits.** Wählen Sie einen neuen Namen und prüfen Sie beide Pfade für `.md` und `.docx`.
- **`No disposition`.** Prüfen Sie in `tasks[].refs`, ob jedem Kritikpunkt, Briefpunkt und bestätigten Problem eine Entscheidung zugeordnet ist.
- **Nur Abstract oder unleserliche Abbildung.** Grenzen Sie die Prüfung ein und benennen Sie benötigte Originalabbildungen, Tabellen und Quellen.
- **Vor dem Versand.** Öffnen Sie die Endfassungen und prüfen Sie Zahlen, Belege, Abbildungen, Seitenumbrüche und Änderungsstellen. Belegen Sie jede Erledigung, entfernen Sie interne Notizen und überlassen Sie den Autoren die Versandentscheidung.

---

[Inhalt](#install) · [SKILL.md](../../SKILL.md) · [reviewer.md](../../references/reviewer.md) · [adjudication.md](../../references/adjudication.md) · [response.md](../../references/response.md) · [output.md](../../references/output.md)
