"""Build the Moodle XML question file for the SEB exam "SQL-Test Variante B".

Usage (from the repository root):
    python tools/build-moodle-quiz.py

Output: SQL Test/SEB/SY302-SQL-Test-B-moodle.xml
Import in Moodle: Kurs -> Fragensammlung -> Import -> Format "Moodle XML".

Each task becomes an essay question (DE + FR text) with the solution stored as
"Informationen für Bewertende" (graderinfo) - students never see it.
The schema/data script is embedded in the intro question as a download link
and as copyable text.
"""
from __future__ import annotations

import base64
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SQL_FILE = ROOT / "SQL Test" / "BikeRental Schema and Data.sql"
OUT = ROOT / "SQL Test" / "SEB" / "SY302-SQL-Test-B-moodle.xml"
CATEGORY = "$course$/top/SY302 SQL-Test B (Veloverleih)"


def cdata(s: str) -> str:
    return "<![CDATA[" + s.replace("]]>", "]]]]><![CDATA[>") + "]]>"


def de_fr(de: str, fr: str) -> str:
    return f"<p>{de}</p><p><em>{fr}</em></p>"


def pre(sql: str) -> str:
    # "@@" als Entity, sonst macht der Moodle-Algebra-Filter aus @@...@@ eine Formel ("SYNTAX ERROR")
    return "<pre>" + html.escape(sql.strip()).replace("@@", "&#64;&#64;") + "</pre>"


def table(name: str, label: str, rows: list[tuple[str, str, str]]) -> str:
    body = "".join(f"<tr><td>{c}</td><td>{t}</td><td>{n}</td></tr>" for c, t, n in rows)
    return (f"<p><strong>{name}</strong> – {label}</p>"
            '<table border="1" cellpadding="3" style="border-collapse:collapse">'
            "<tr><th>Spalte / <em>colonne</em></th><th>Typ / <em>type</em></th><th></th></tr>"
            f"{body}</table>")


SCHEMA = (
    table("customer", "Kunden / <em>clients</em>", [
        ("customer_id", "INT", "PK"), ("firstname", "VARCHAR(30)", "NOT NULL"),
        ("lastname", "VARCHAR(30)", "NOT NULL"), ("address", "VARCHAR(30)", ""),
        ("mobilephone", "VARCHAR(15)", "NOT NULL"), ("zip", "VARCHAR(10)", "NOT NULL"),
        ("city", "VARCHAR(30)", "NOT NULL")])
    + table("bike", "Velos / <em>vélos</em>", [
        ("bike_id", "INT", "PK"),
        ("framenumber", "VARCHAR(20)", "NOT NULL (Rahmennummer / <em>numéro de cadre</em>)"),
        ("biketype", "VARCHAR(20)", "'E-Bike', 'City', 'Mountain'"), ("brand", "VARCHAR(20)", ""),
        ("color", "VARCHAR(20)", ""),
        ("inventorynumber", "VARCHAR(10)", "Inventarnummer / <em>numéro d'inventaire</em>")])
    + table("bikerental", "Ausleihen / <em>locations</em>", [
        ("customer_id", "INT", "PK, FK → customer"), ("bike_id", "INT", "PK, FK → bike"),
        ("startrental", "DATE", "PK"),
        ("endrental", "DATE", "NULL = noch ausgeliehen / <em>encore loué</em>"),
        ("startkmcounter", "INT", ""), ("endkmcounter", "INT", ""),
        ("price", "DECIMAL(8,2)", "Mietpreis CHF / <em>prix de location CHF</em>"),
        ("remarks", "VARCHAR(4096)", "")])
    + table("bikerepair", "Reparaturen / <em>réparations</em>", [
        ("bikerepair_id", "INT", "PK"), ("bike_id", "INT", "PK, FK → bike"),
        ("repairstart", "DATE", "NOT NULL"), ("repairend", "DATE", ""),
        ("repaircosts", "DECIMAL(8,2)", ""),
        ("warrantyrepair", "BOOLEAN", "Garantiefall / <em>cas de garantie</em>"),
        ("repairreason", "VARCHAR(4096)", "")])
    + "<p>Beziehungen / <em>relations</em> : customer 1 – n bikerental n – 1 bike 1 – n bikerepair</p>"
)


def intro_question(sql_text: str) -> str:
    fname = SQL_FILE.name
    text = (
        de_fr("<strong>Hilfsmittel:</strong> Erlaubt sind HeidiSQL mit Ihrer eigenen MariaDB, ein A4-Blatt "
              "und die «SQL CheatChart». Kommunikation mit anderen Personen oder betrügerische Aktivitäten "
              "werden mit der Note 1.0 sanktioniert. Dauer: 60 Minuten, 100 Punkte.",
              "<strong>Moyens auxiliaires :</strong> HeidiSQL avec votre propre MariaDB, une feuille A4 et le "
              "« SQL CheatChart » sont autorisés. Communiquer avec d'autres personnes ou se livrer à des "
              "activités frauduleuses est sanctionné par la note 1.0. Durée : 60 minutes, 100 points.")
        + de_fr("Die Datenbank <code>bikerental</code> gehört zu einem Veloverleih. Unten ist das logische "
                "Datenbankschema mit allen Datentypen.",
                "La base de données <code>bikerental</code> appartient à une location de vélos. Ci-dessous "
                "le schéma logique avec tous les types de données.")
        + SCHEMA
        + "<h4>Aufgabe 1 / <em>Tâche 1</em></h4>"
        + de_fr(f'Laden Sie <a href="@@PLUGINFILE@@/{fname.replace(" ", "%20")}">{html.escape(fname)}</a> '
                "herunter (oder kopieren Sie das Script unten) und führen Sie es in HeidiSQL aus, so dass die "
                "Datenbank in Ihrem MariaDB / MySQL Server erstellt wird.",
                "Téléchargez le fichier ci-dessus (ou copiez le script ci-dessous) et exécutez-le dans HeidiSQL "
                "pour que la base de données soit créée dans votre serveur MariaDB / MySQL.")
        + de_fr("Schreiben Sie Ihre Lösungen zu den Aufgaben 2–5 in die Antwortfelder. Testen Sie die "
                "Statements in HeidiSQL und kopieren Sie sie hierher. Abgegeben wird nur, was in Moodle steht.",
                "Écrivez vos solutions aux exercices 2–5 dans les champs de réponse. Testez les commandes dans "
                "HeidiSQL et copiez-les ici. Seul ce qui figure dans Moodle est évalué.")
        + pre(sql_text)
    )
    b64 = base64.b64encode(sql_text.encode("utf-8")).decode("ascii")
    return f"""  <question type="description">
    <name><text>B-0 Einleitung, Schema, Aufgabe 1</text></name>
    <questiontext format="html">
      <text>{cdata(text)}</text>
      <file name="{html.escape(fname)}" path="/" encoding="base64">{b64}</file>
    </questiontext>
    <generalfeedback format="html"><text></text></generalfeedback>
    <defaultgrade>0</defaultgrade>
    <penalty>0</penalty>
    <hidden>0</hidden>
    <idnumber>SQL-B-0</idnumber>
  </question>
"""


def essay(idnr: str, title: str, points: int, de: str, fr: str, solution: str, *,
          lines: int = 8, editor: bool = False, attachments: int = 0) -> str:
    fmt = "editor" if editor else "monospaced"
    filetypes = ".xlsx,.ods,.csv,.png,.jpg,.pdf" if attachments else ""
    return f"""  <question type="essay">
    <name><text>{html.escape(f"{idnr} {title}")}</text></name>
    <questiontext format="html">
      <text>{cdata(f"<p><strong>{idnr} {title}</strong> [{points} Punkte / <em>points</em>]</p>" + de_fr(de, fr))}</text>
    </questiontext>
    <generalfeedback format="html"><text></text></generalfeedback>
    <defaultgrade>{points}</defaultgrade>
    <penalty>0</penalty>
    <hidden>0</hidden>
    <idnumber>SQL-B-{idnr}</idnumber>
    <responseformat>{fmt}</responseformat>
    <responserequired>{0 if attachments else 1}</responserequired>
    <responsefieldlines>{lines}</responsefieldlines>
    <minwordlimit></minwordlimit>
    <maxwordlimit></maxwordlimit>
    <attachments>{attachments}</attachments>
    <attachmentsrequired>0</attachmentsrequired>
    <maxbytes>0</maxbytes>
    <filetypeslist>{filetypes}</filetypeslist>
    <graderinfo format="html">
      <text>{cdata(solution)}</text>
    </graderinfo>
    <responsetemplate format="html"><text></text></responsetemplate>
  </question>
"""


def sol(result: str, sql: str, note: str = "") -> str:
    return (f"<p><strong>Resultat:</strong> {result}</p>" if result else "") + pre(sql) + (
        f"<p>{note}</p>" if note else "")


QUESTIONS = [
    essay("2.1", "Count rows", 5,
          "Schreiben Sie das SQL-Statement, um die Anzahl der Velos (bike) zu ermitteln.",
          "Écrivez la commande SQL pour déterminer le nombre de vélos (bike).",
          sol("8", "SELECT COUNT(*) FROM bike;"), lines=5),
    essay("2.2", "Count rows", 5,
          "Schreiben Sie das SQL-Statement, um die Anzahl der E-Bikes (biketype = 'E-Bike') zu ermitteln.",
          "Écrivez la commande SQL pour déterminer le nombre de vélos électriques (biketype = 'E-Bike').",
          sol("4", "SELECT COUNT(*) FROM bike WHERE biketype = 'E-Bike';"), lines=5),
    essay("2.3", "Find data", 5,
          "Schreiben Sie das SQL-Statement, um alle Velos aufzulisten, die noch nie ausgeliehen wurden.",
          "Écrivez la commande SQL pour lister tous les vélos qui n'ont jamais été loués.",
          sol("bike_id 5, 6, 7, 8",
              "SELECT * FROM bike\nWHERE bike_id NOT IN (SELECT bike_id FROM bikerental);\n\n-- oder\n"
              "SELECT b.* FROM bike b\nLEFT JOIN bikerental r ON r.bike_id = b.bike_id\nWHERE r.bike_id IS NULL;",
              "INNER JOIN / falsche Logik: max. 2 Punkte.")),
    essay("2.4", "Sum", 5,
          "Wie viel Mietertrag (price) wurde mit allen Ausleihen insgesamt eingenommen?",
          "Quel est le revenu total de location (price) de toutes les locations ?",
          sol("405.00", "SELECT SUM(price) FROM bikerental;"), lines=5),
    essay("2.5", "Average", 5,
          "Wie viele Kilometer wurden im Schnitt pro abgeschlossener Ausleihe gefahren?",
          "Combien de kilomètres ont été parcourus en moyenne par location terminée ?",
          sol("78.3333 (470 km / 6 Ausleihen)",
              "SELECT AVG(endkmcounter - startkmcounter) FROM bikerental\nWHERE endkmcounter IS NOT NULL;",
              "WHERE ist optional, AVG() ignoriert NULL."), lines=5),
    essay("3.1", "JOIN two tables", 10,
          "Schreiben Sie das SQL-Statement, um alle Velos aufzulisten, inklusive allfälliger Reparaturen. "
          "Geben Sie die Felder framenumber, brand, biketype sowie repairstart, repaircosts und warrantyrepair "
          "aus, sortiert nach repairstart und brand.",
          "Écrivez la commande SQL pour lister tous les vélos, y compris les éventuelles réparations. Affichez "
          "les champs framenumber, brand, biketype ainsi que repairstart, repaircosts et warrantyrepair, triés "
          "par repairstart et brand.",
          sol("8 Zeilen, Velos 5, 7, 8 mit NULL",
              "SELECT b.framenumber, b.brand, b.biketype,\n       r.repairstart, r.repaircosts, r.warrantyrepair\n"
              "FROM bike b\nLEFT JOIN bikerepair r ON r.bike_id = b.bike_id\nORDER BY r.repairstart, b.brand;",
              "INNER JOIN statt LEFT JOIN: max. 6 Punkte."), lines=10),
    essay("3.2", "JOIN 3 tables", 10,
          "Schreiben Sie das SQL-Statement, um alle Velos aufzulisten, die momentan ausgeliehen sind (noch kein "
          "endrental), inklusive Vorname und Nachname des Kunden sowie Inventarnummer (inventorynumber) und Typ "
          "des Velos.",
          "Écrivez la commande SQL pour lister tous les vélos actuellement loués (pas encore de endrental), y "
          "compris le prénom et le nom du client ainsi que le numéro d'inventaire (inventorynumber) et le type du "
          "vélo.",
          sol("Marc Rochat (VB-1002, E-Bike), Sophie Baumann (VB-1004, Mountain)",
              "SELECT c.firstname, c.lastname, b.inventorynumber, b.biketype\nFROM bikerental r\n"
              "JOIN customer c ON c.customer_id = r.customer_id\nJOIN bike b ON b.bike_id = r.bike_id\n"
              "WHERE r.endrental IS NULL;",
              "<code>= NULL</code> statt <code>IS NULL</code>: −3 Punkte."), lines=10),
    essay("4.1", "Insert new data", 5,
          "Schreiben Sie das SQL-Statement, um sich selbst als Kunde hinzuzufügen.",
          "Écrivez la commande SQL pour vous ajouter comme client.",
          sol("", "INSERT INTO customer (customer_id, firstname, lastname,\n"
                  "                      address, mobilephone, zip, city)\n"
                  "VALUES (307, 'Max', 'Muster',\n        'Sportstrasse 2', '079-9998877', '2540', 'Grenchen');",
              "ID frei wählbar (kein AUTO_INCREMENT), alle NOT-NULL-Spalten gefüllt.")),
    essay("4.2", "Insert new data", 5,
          "Schreiben Sie das SQL-Statement, um für sich eine Ausleihe des Velos mit der Inventarnummer VB-1005 "
          "hinzuzufügen. Der Kilometerzähler steht bei 310 km.",
          "Écrivez la commande SQL pour ajouter une location du vélo avec le numéro d'inventaire VB-1005 pour "
          "vous-même. Le compteur kilométrique indique 310 km.",
          sol("", "INSERT INTO bikerental (customer_id, bike_id,\n                        startrental, startkmcounter)\n"
                  "VALUES (307, 5, CURDATE(), 310);",
              "bike_id 5 direkt oder per Subquery über inventorynumber.")),
    essay("4.3", "Modify data", 5,
          "Das Velo mit der Rahmennummer FR200311 wurde neu lackiert und ist jetzt 'Yellow'. Notieren Sie das "
          "UPDATE-Statement, um den Datenbankeintrag anzupassen.",
          "Le vélo avec le numéro de cadre FR200311 a été repeint et il est maintenant 'Yellow'. Notez la "
          "commande UPDATE pour adapter l'entrée de la base de données.",
          sol("", "UPDATE bike SET color = 'Yellow' WHERE framenumber = 'FR200311';",
              "Ohne WHERE: 0 Punkte."), lines=5),
    essay("4.4", "Modify data", 5,
          "Die Ausleihe des Velos mit ID 2 ist heute beendet worden. Der Kilometerzähler steht bei 2480 km, der "
          "Mietpreis beträgt CHF 150.–. Schreiben Sie den SQL-UPDATE-Befehl, um den Datenbankeintrag anzupassen.",
          "La location du vélo avec l'ID 2 s'est terminée aujourd'hui. Le compteur indique 2480 km, le prix de "
          "location est de CHF 150.–. Écrivez la commande SQL UPDATE pour ajuster l'entrée dans la base de "
          "données.",
          sol("", "UPDATE bikerental\nSET endrental = CURDATE(), endkmcounter = 2480, price = 150.00\n"
                  "WHERE bike_id = 2 AND endrental IS NULL;",
              "Nur <code>WHERE bike_id = 2</code>: volle Punkte, Hinweis geben.")),
    essay("4.5", "Delete data", 5,
          "Die Reparatur des Velos mit ID 6 vom 11. August 2025 wurde fälschlicherweise im System erfasst. "
          "Löschen Sie den Datensatz in der Tabelle bikerepair.",
          "La réparation du vélo avec l'ID 6 du 11 août 2025 a été saisie par erreur dans le système. Supprimez "
          "l'enregistrement dans la table bikerepair.",
          sol("", "DELETE FROM bikerepair\nWHERE bike_id = 6 AND repairstart = '2025-08-11';\n\n-- oder\n"
                  "DELETE FROM bikerepair WHERE bikerepair_id = 405;",
              "Ohne WHERE: 0 Punkte."), lines=5),
    essay("5.1", "Create access matrix", 15,
          "Die drei Benutzergruppen <strong>Werkstatt</strong>, <strong>Verleihschalter</strong> und "
          "<strong>Buchhaltung</strong> haben unterschiedliche Zugriffsrechte:</p><ul>"
          "<li>Werkstatt: Volle Rechte auf bike und bikerepair, kein Zugriff auf andere Tabellen</li>"
          "<li>Verleihschalter: Volle Rechte auf customer und bikerental, Leserechte auf bike</li>"
          "<li>Buchhaltung: Leserechte auf alle Tabellen</li></ul><p>Erstellen Sie die "
          "Zugriffs-/Berechtigungsmatrix dazu: als Tabelle im Antwortfeld oder als Datei (Excel, Bild, PDF).",
          "Les trois groupes d'utilisateurs <strong>atelier</strong>, <strong>guichet de location</strong> et "
          "<strong>comptabilité</strong> ont des droits d'accès différents :</em></p><ul>"
          "<li><em>Atelier : droits complets sur bike et bikerepair, pas d'accès aux autres tables</em></li>"
          "<li><em>Guichet de location : droits complets sur customer et bikerental, droits de lecture sur "
          "bike</em></li><li><em>Comptabilité : droits de lecture sur toutes les tables</em></li></ul><p><em>"
          "Établissez la matrice d'accès/d'autorisation : sous forme de tableau dans le champ de réponse ou "
          "de fichier (Excel, image, PDF).",
          '<table border="1" cellpadding="3" style="border-collapse:collapse">'
          "<tr><th>Tabelle</th><th>Werkstatt</th><th>Verleihschalter</th><th>Buchhaltung</th></tr>"
          "<tr><td>customer</td><td>–</td><td>S I U D</td><td>S</td></tr>"
          "<tr><td>bike</td><td>S I U D</td><td>S</td><td>S</td></tr>"
          "<tr><td>bikerental</td><td>–</td><td>S I U D</td><td>S</td></tr>"
          "<tr><td>bikerepair</td><td>S I U D</td><td>–</td><td>S</td></tr></table>"
          "<p>12 Felder je ~1 Punkt, +3 für Darstellung.</p>",
          lines=12, editor=True, attachments=1),
    essay("5.2", "Write DCL commands", 15,
          "Schreiben Sie die notwendigen GRANT-Befehle, um die oben definierte Berechtigungsmatrix umzusetzen.",
          "Écrivez les commandes GRANT nécessaires pour mettre en œuvre la matrice d'autorisation définie "
          "ci-dessus.",
          sol("", "CREATE ROLE werkstatt;\nCREATE ROLE verleihschalter;\nCREATE ROLE buchhaltung;\n"
                  "GRANT SELECT, INSERT, UPDATE, DELETE ON bikerental.bike TO werkstatt;\n"
                  "GRANT SELECT, INSERT, UPDATE, DELETE ON bikerental.bikerepair TO werkstatt;\n"
                  "GRANT SELECT, INSERT, UPDATE, DELETE ON bikerental.customer TO verleihschalter;\n"
                  "GRANT SELECT, INSERT, UPDATE, DELETE ON bikerental.bikerental TO verleihschalter;\n"
                  "GRANT SELECT ON bikerental.bike TO verleihschalter;\n"
                  "GRANT SELECT ON bikerental.* TO buchhaltung;",
              "Rollen oder direkt an Benutzer, ALL PRIVILEGES ok. Werkstatt 5, Verleihschalter 5, "
              "Buchhaltung 3, Syntax 2."), lines=15),
]


def main() -> None:
    sql_text = SQL_FILE.read_text(encoding="utf-8")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<quiz>\n'
           f'  <question type="category">\n    <category><text>{CATEGORY}</text></category>\n  </question>\n'
           + intro_question(sql_text) + "".join(QUESTIONS) + "</quiz>\n")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(xml, encoding="utf-8", newline="\n")
    print(OUT)


if __name__ == "__main__":
    main()
