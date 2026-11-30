# SQL-Test Variante B als Moodle-Test mit Safe Exam Browser

Anleitung für Lehrpersonen. Die Studierenden lösen den Test in Moodle im Safe Exam Browser (SEB).

HeidiSQL bleibt erlaubt: die Statements werden an der eigenen MariaDB getestet und dann in die Moodle-Antwortfelder kopiert.

Dateien in diesem Ordner:

- `SY302-SQL-Test-B-moodle.xml` – Fragen für den Import in Moodle (DE/FR, 100 Punkte)
- Erzeugt mit `python tools/build-moodle-quiz.py`. Fragen nur im Script ändern, dann neu erzeugen und neu importieren.

Die Papierversion (`SQL Test/SY302 SQL-Test-B.pdf`) bleibt als Rückfallebene, falls SEB am Prüfungstag nicht funktioniert.

## 1. Fragen importieren

1. Moodle-Kurs → **Fragensammlung** → **Import**.
2. Format **Moodle XML** wählen und `SY302-SQL-Test-B-moodle.xml` hochladen.
3. Die Fragen landen in der Kategorie **SY302 SQL-Test B (Veloverleih)**:

| Frage | Typ | Punkte |
|---|---|---|
| B-0 Einleitung, Schema, Aufgabe 1 | Beschreibung (mit Download des SQL-Scripts) | 0 |
| 2.1–2.5 | Freitext, Festbreitenschrift | je 5 |
| 3.1, 3.2 | Freitext, Festbreitenschrift | je 10 |
| 4.1–4.5 | Freitext, Festbreitenschrift | je 5 |
| 5.1 Zugriffsmatrix | Freitext mit Editor (Tabelle) + 1 Datei-Upload (xlsx, ods, csv, png, jpg, pdf) | 15 |
| 5.2 GRANT-Befehle | Freitext, Festbreitenschrift | 15 |

Die Musterlösung steht bei jeder Frage unter **Informationen für Bewertende**. Die Studierenden sehen sie nicht.

## 2. Test anlegen

Neue Aktivität **Test** im Kurs, nur für die betroffene Person sichtbar (Voraussetzung «Person» oder eigene Gruppe).

- **Zeit:** Zeitbegrenzung 60 Minuten, «Offene Versuche werden automatisch abgegeben».
- **Bewertung:** 1 Versuch, Bestehensgrenze leer lassen.
- **Fragenanordnung:** alle Fragen auf einer Seite oder eine Aufgabe pro Seite, Navigation **frei**.
- **Fragenverhalten:** «Spätere Auswertung» (deferred feedback), Antworten nicht mischen.
- **Überprüfungsoptionen:** während und direkt nach dem Versuch alles ausschalten, damit keine Musterlösung angezeigt wird.
- **Fragen hinzufügen:** alle 15 Fragen der Kategorie in der Reihenfolge B-0, 2.1 … 5.2. Maximalpunktzahl 100.

## 3. Safe Exam Browser konfigurieren

In den Testeinstellungen unter **Safe Exam Browser** gibt es «Manuell konfigurieren». Damit lassen sich aber keine zusätzlichen Programme freigeben. Für HeidiSQL braucht es deshalb eine eigene Konfigurationsdatei: **«Ja – Eigene Konfiguration hochladen»**.

Eine fertige Datei liegt in diesem Ordner: `SY302-SQL-Test-B.seb` (unverschlüsselte XML-Plist, HeidiSQL erlaubt, Zwischenablage frei, Down-/Uploads erlaubt, kein Quit-Passwort). Vor dem Hochladen die **Start URL** (`startURL`) auf die URL des neuen Moodle-Tests anpassen; sie enthält die Kursmodul-ID (`view.php?id=…`), die jedes Jahr anders ist. Ein Quit-Passwort lässt sich bei Bedarf im SEB Config Tool ergänzen.

Im Moodle-Test zusätzlich unter **Filter** die Filter «Algebraische Notation» und «TeX-Notation» ausschalten: sonst macht Moodle aus `@@CHARACTER_SET_CLIENT` im angezeigten Script eine Formel («SYNTAX ERROR»). Im XML ab jetzt bereits entschärft.

### Konfigurationsdatei mit dem SEB Config Tool (Windows) selbst erstellen

| Register | Einstellung |
|---|---|
| General | **Start URL:** URL des Moodle-Tests. **Quit/Unlock Password** setzen. |
| Config File | «Use SEB settings file for: **Starting an exam**». |
| Down/Uploads | **Allow downloading and uploading files** aktivieren (Download des SQL-Scripts, Upload bei 5.1). |
| Applications → Permitted Processes | **Add** → Title `HeidiSQL`, Executable `heidisql.exe`, «Allow user to select location of application» aktivieren (HeidiSQL ist je nach Installation in `C:\Program Files\HeidiSQL` oder in Laragon). |
| Applications → Prohibited Processes | Standardliste belassen (Chat-, Screen-Sharing- und Remote-Programme bleiben gesperrt). |
| Security | Zwischenablage erlauben (je nach SEB-Version «Clipboard policy: Allow»), damit Statements aus HeidiSQL nach Moodle kopiert werden können. Kiosk-Modus «Create new desktop» belassen. |
| User Interface | Taskleiste anzeigen: HeidiSQL wird über die SEB-Taskleiste gestartet. |
| Exam | «Use Browser Exam Key and Configuration Key» aktiviert lassen. Moodle prüft den Configuration Key automatisch. |

Datei speichern (z.B. `SY302-SQL-Test-B.seb`) und im Test unter **Safe Exam Browser → Eigene Konfiguration hochladen** hochladen. «SEB-Downloadlink anzeigen» und «Link zum Herunterladen der Konfiguration anzeigen» aktivieren.

Für den Test wird die **lokale MariaDB** auf dem Laptop verwendet (HeidiSQL-Verbindung auf `127.0.0.1`, Port 3306), nicht der Raspberry Pi. Das ist einfacher und robuster: kein SSH-Tunnel, kein zusätzliches Programm (`plink.exe`) in SEB freigeben, keine Abhängigkeit vom Netzwerk im Prüfungsraum. Die MariaDB läuft als Dienst im Hintergrund und wird von SEB nicht blockiert.

## 4. Vorbereitung mit der/dem Studierenden

- SEB ist installiert (aktuelle Version von safeexambrowser.org).
- MariaDB ist lokal installiert und läuft als Dienst; in HeidiSQL ist eine Verbindung auf `127.0.0.1` mit Benutzer `root` (oder eigenem Benutzer mit Rechten zum Anlegen von Datenbanken und Rollen) gespeichert und getestet. Für Aufgabe 5.2 braucht der Benutzer `CREATE ROLE`/`GRANT`-Rechte.
- **Probelauf vor dem Prüfungstag:** Einen zweiten Test «SEB-Probetest» mit derselben .seb-Datei und einer Übungsfrage anlegen. Darin prüfen: HeidiSQL startet aus der SEB-Taskleiste, ein `SELECT 1` läuft, Kopieren nach Moodle klappt, Download und Upload funktionieren.
- Unter macOS verhält sich SEB bei erlaubten Programmen anders als unter Windows → dort unbedingt den Probelauf machen.

## 5. Bewerten

Moodle → Test → **Ergebnisse → Manuelle Bewertung**. Bei jeder Frage wird die Musterlösung mit Bewertungshinweisen angezeigt. Ausführliche Hinweise stehen in `SQL Test/SY302 SQL-Test-B-Loesung.pdf`.
