# SY302 Datenbanken – SQL-Test (Variante B)

| Person | |
|---|---|
| **Vorname, Name / Prénom, nom** | |
| **Klasse / Classe** | |
| **Datum / Date** | |
| **Unterschrift / Signature** | |

| Bewertung / Évaluation | |
|---|---|
| **Maximale Punktzahl / Points maximum** | 100 Punkte / points |
| **Erreichte Punkte / Points obtenus** | |
| **Note** | |
| **Form** | Einzelarbeit / *Travail individuel* |
| **Dauer / Durée** | 60 Minuten / *minutes* |

**Hilfsmittel:** Keine Hilfsmittel erlaubt, nur ein A4-Blatt als Unterlagen sowie die «SQL CheatChart».

Kommunizieren mit Mitschülern oder anderen Personen auf elektronischem und nicht elektronischem Weg oder betrügerische Aktivitäten werden mit der Note 1.0 sanktioniert.

***Moyens auxiliaires :** Aucun support n'est autorisé, à l'exception d'une feuille A4 comme support et du « SQL CheatChart ».*

*Communiquer avec des camarades de classe ou d'autres personnes par des moyens électroniques ou non, ou se livrer à des activités frauduleuses, est sanctionné par la note 1.0.*

## Datenbankschema / Schéma de la base de données

**Die Datenbank `bikerental` gehört zu einem Veloverleih. Unten ist das logische Datenbankschema mit allen Datentypen.**

***La base de données `bikerental` appartient à une location de vélos. Ci-dessous le schéma logique avec tous les types de données.***

**customer** – Kunden / *clients*

| Spalte / Colonne | Typ / Type | |
|---|---|---|
| customer_id | INT | PK |
| firstname | VARCHAR(30) | NOT NULL |
| lastname | VARCHAR(30) | NOT NULL |
| address | VARCHAR(30) | |
| mobilephone | VARCHAR(15) | NOT NULL |
| zip | VARCHAR(10) | NOT NULL |
| city | VARCHAR(30) | NOT NULL |

**bike** – Velos / *vélos*

| Spalte / Colonne | Typ / Type | |
|---|---|---|
| bike_id | INT | PK |
| framenumber | VARCHAR(20) | NOT NULL (Rahmennummer / *numéro de cadre*) |
| biketype | VARCHAR(20) | 'E-Bike', 'City', 'Mountain' |
| brand | VARCHAR(20) | |
| color | VARCHAR(20) | |
| inventorynumber | VARCHAR(10) | Inventarnummer / *numéro d'inventaire* |

**bikerental** – Ausleihen / *locations*

| Spalte / Colonne | Typ / Type | |
|---|---|---|
| customer_id | INT | PK, FK → customer |
| bike_id | INT | PK, FK → bike |
| startrental | DATE | PK |
| endrental | DATE | NULL = noch ausgeliehen / *encore loué* |
| startkmcounter | INT | |
| endkmcounter | INT | |
| price | DECIMAL(8,2) | Mietpreis CHF / *prix de location CHF* |
| remarks | VARCHAR(4096) | |

**bikerepair** – Reparaturen / *réparations*

| Spalte / Colonne | Typ / Type | |
|---|---|---|
| bikerepair_id | INT | PK |
| bike_id | INT | PK, FK → bike |
| repairstart | DATE | NOT NULL |
| repairend | DATE | |
| repaircosts | DECIMAL(8,2) | |
| warrantyrepair | BOOLEAN | Garantiefall / *cas de garantie* |
| repairreason | VARCHAR(4096) | |

Beziehungen / *Relations* : customer 1 – n bikerental n – 1 bike 1 – n bikerepair

Mit der Datei `BikeRental Schema and Data.sql` kann die Datenbank in MariaDB / MySQL erstellt werden.

*Le fichier `BikeRental Schema and Data.sql` permet de créer la base de données dans MariaDB / MySQL.*

### Aufgabe 1 / Tâche 1

Führen Sie das Script in HeidiSQL aus, so dass die Datenbank in Ihrem MariaDB / MySQL Server erstellt wird.

*Exécutez le script dans HeidiSQL pour que la base de données soit créée dans votre serveur MariaDB / MySQL.*

**Die Lösungen zu den Aufgaben 2–5 können als .SQL-Datei oder schriftlich auf diesen Blättern abgegeben werden.**

***Les solutions aux exercices 2–5 peuvent être remises sous forme de fichier .SQL ou sous forme écrite sur ces feuilles.***

## Aufgabe 2 / Exercice 2, SELECT STATEMENTS, Total 25 Punkte / points

**2.1 Count rows** [5 Punkte / points]

Schreiben Sie das SQL-Statement, um die Anzahl der Velos (bike) zu ermitteln.

*Écrivez la commande SQL pour déterminer le nombre de vélos (bike).*

&nbsp;

&nbsp;

**2.2 Count rows** [5 Punkte / points]

Schreiben Sie das SQL-Statement, um die Anzahl der E-Bikes (biketype = 'E-Bike') zu ermitteln.

*Écrivez la commande SQL pour déterminer le nombre de vélos électriques (biketype = 'E-Bike').*

&nbsp;

&nbsp;

**2.3 Find data** [5 Punkte / points]

Schreiben Sie das SQL-Statement, um alle Velos aufzulisten, die noch nie ausgeliehen wurden.

*Écrivez la commande SQL pour lister tous les vélos qui n'ont jamais été loués.*

&nbsp;

&nbsp;

**2.4 Sum** [5 Punkte / points]

Wie viel Mietertrag (price) wurde mit allen Ausleihen insgesamt eingenommen?

*Quel est le revenu total de location (price) de toutes les locations ?*

&nbsp;

&nbsp;

**2.5 Average** [5 Punkte / points]

Wie viele Kilometer wurden im Schnitt pro abgeschlossener Ausleihe gefahren?

*Combien de kilomètres ont été parcourus en moyenne par location terminée ?*

&nbsp;

&nbsp;

## Aufgabe 3 / Exercice 3, SELECT JOIN STATEMENTS, Total 20 Punkte / points

**3.1 JOIN two tables** [10 Punkte / points]

Schreiben Sie das SQL-Statement, um alle Velos aufzulisten, inklusive allfälliger Reparaturen.

Geben Sie die Felder framenumber, brand, biketype sowie repairstart, repaircosts und warrantyrepair aus, sortiert nach repairstart und brand.

*Écrivez la commande SQL pour lister tous les vélos, y compris les éventuelles réparations.*

*Affichez les champs framenumber, brand, biketype ainsi que repairstart, repaircosts et warrantyrepair, triés par repairstart et brand.*

&nbsp;

&nbsp;

&nbsp;

**3.2 JOIN 3 tables** [10 Punkte / points]

Schreiben Sie das SQL-Statement, um alle Velos aufzulisten, die momentan ausgeliehen sind (noch kein endrental), inklusive Vorname und Nachname des Kunden sowie Inventarnummer (inventorynumber) und Typ des Velos.

*Écrivez la commande SQL pour lister tous les vélos actuellement loués (pas encore de endrental), y compris le prénom et le nom du client ainsi que le numéro d'inventaire (inventorynumber) et le type du vélo.*

&nbsp;

&nbsp;

&nbsp;

## Aufgabe 4 / Exercice 4, Modify data, Total 25 Punkte / points

**4.1 Insert new data** [5 Punkte / points]

Schreiben Sie das SQL-Statement, um sich selbst als Kunde hinzuzufügen.

*Écrivez la commande SQL pour vous ajouter comme client.*

&nbsp;

&nbsp;

**4.2 Insert new data** [5 Punkte / points]

Schreiben Sie das SQL-Statement, um für sich eine Ausleihe des Velos mit der Inventarnummer VB-1005 hinzuzufügen. Der Kilometerzähler steht bei 310 km.

*Écrivez la commande SQL pour ajouter une location du vélo avec le numéro d'inventaire VB-1005 pour vous-même. Le compteur kilométrique indique 310 km.*

&nbsp;

&nbsp;

**4.3 Modify data** [5 Punkte / points]

Das Velo mit der Rahmennummer FR200311 wurde neu lackiert und ist jetzt 'Yellow'. Notieren Sie das UPDATE-Statement, um den Datenbankeintrag anzupassen.

*Le vélo avec le numéro de cadre FR200311 a été repeint et il est maintenant 'Yellow'. Notez la commande UPDATE pour adapter l'entrée de la base de données.*

&nbsp;

&nbsp;

**4.4 Modify data** [5 Punkte / points]

Die Ausleihe des Velos mit ID 2 ist heute beendet worden. Der Kilometerzähler steht bei 2480 km, der Mietpreis beträgt CHF 150.–. Schreiben Sie den SQL-UPDATE-Befehl, um den Datenbankeintrag anzupassen.

*La location du vélo avec l'ID 2 s'est terminée aujourd'hui. Le compteur indique 2480 km, le prix de location est de CHF 150.–. Écrivez la commande SQL UPDATE pour ajuster l'entrée dans la base de données.*

&nbsp;

&nbsp;

**4.5 Delete data** [5 Punkte / points]

Die Reparatur des Velos mit ID 6 vom 11. August 2025 wurde fälschlicherweise im System erfasst. Löschen Sie den Datensatz in der Tabelle bikerepair.

*La réparation du vélo avec l'ID 6 du 11 août 2025 a été saisie par erreur dans le système. Supprimez l'enregistrement dans la table bikerepair.*

&nbsp;

&nbsp;

## Aufgabe 5 / Exercice 5, Access rights, Total 30 Punkte / points

**5.1 Create access matrix** [15 Punkte / points]

Die drei Benutzergruppen **Werkstatt**, **Verleihschalter** und **Buchhaltung** haben unterschiedliche Zugriffsrechte:

- Werkstatt: Volle Rechte auf bike und bikerepair, kein Zugriff auf andere Tabellen
- Verleihschalter: Volle Rechte auf customer und bikerental, Leserechte auf bike
- Buchhaltung: Leserechte auf alle Tabellen

Erstellen Sie die Zugriffs-/Berechtigungsmatrix dazu (kann als Excel oder Grafik abgegeben werden).

*Les trois groupes d'utilisateurs **atelier**, **guichet de location** et **comptabilité** ont des droits d'accès différents :*

- *Atelier : droits complets sur bike et bikerepair, pas d'accès aux autres tables*
- *Guichet de location : droits complets sur customer et bikerental, droits de lecture sur bike*
- *Comptabilité : droits de lecture sur toutes les tables*

*Établissez la matrice d'accès/d'autorisation à cet effet (peut être remise sous forme d'Excel ou de graphique).*

&nbsp;

&nbsp;

&nbsp;

**5.2 Write DCL commands** [15 Punkte / points]

Schreiben Sie die notwendigen GRANT-Befehle, um die oben definierte Berechtigungsmatrix umzusetzen.

*Écrivez les commandes GRANT nécessaires pour mettre en œuvre la matrice d'autorisation définie ci-dessus.*
