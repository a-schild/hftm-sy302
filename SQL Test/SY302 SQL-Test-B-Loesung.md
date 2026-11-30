# SY302 SQL-Test (Variante B) – Lösungen / Solutions

Nur für Lehrpersonen. Datenbank: `BikeRental Schema and Data.sql`.

Die Resultate gelten für den Originalzustand der Daten (vor Aufgabe 4).

*Réservé aux enseignants. Les résultats se réfèrent à l'état initial des données (avant l'exercice 4).*

## Aufgabe 2 / Exercice 2 (25 Punkte / points)

**2.1** – Resultat / *résultat* : 8

```sql
SELECT COUNT(*) FROM bike;
```

**2.2** – Resultat / *résultat* : 4

```sql
SELECT COUNT(*) FROM bike WHERE biketype = 'E-Bike';
```

**2.3** – Resultat / *résultat* : bike_id 5, 6, 7, 8

```sql
SELECT * FROM bike
WHERE bike_id NOT IN (SELECT bike_id FROM bikerental);

-- oder / ou
SELECT b.*
FROM bike b
LEFT JOIN bikerental r ON r.bike_id = b.bike_id
WHERE r.bike_id IS NULL;
```

**2.4** – Resultat / *résultat* : 405.00

```sql
SELECT SUM(price) FROM bikerental;
```

**2.5** – Resultat / *résultat* : 78.3333 (470 km / 6 Ausleihen)

```sql
SELECT AVG(endkmcounter - startkmcounter) FROM bikerental
WHERE endkmcounter IS NOT NULL;
```

Offene Ausleihen ergeben `NULL` und werden von `AVG()` ohnehin ignoriert – die WHERE-Bedingung ist also optional.

*Les locations en cours donnent `NULL` et sont ignorées par `AVG()` – la condition WHERE est donc facultative.*

Bewertung / *évaluation* : je 5 Punkte; Syntaxfehler −1, falsche Tabelle/Spalte −2, falsche Logik (z.B. INNER JOIN bei 2.3) max. 2 Punkte.

## Aufgabe 3 / Exercice 3 (20 Punkte / points)

**3.1** – 8 Zeilen; Velos ohne Reparatur (5, 7, 8) mit NULL-Werten (in MariaDB zuoberst sortiert).

*8 lignes ; les vélos sans réparation (5, 7, 8) avec des valeurs NULL.*

```sql
SELECT b.framenumber, b.brand, b.biketype,
       r.repairstart, r.repaircosts, r.warrantyrepair
FROM bike b
LEFT JOIN bikerepair r ON r.bike_id = b.bike_id
ORDER BY r.repairstart, b.brand;
```

Entscheidend ist der **LEFT JOIN** (alle Velos). Mit INNER JOIN max. 6 Punkte.

*Le **LEFT JOIN** est essentiel (tous les vélos). Avec INNER JOIN max. 6 points.*

**3.2** – Resultat / *résultat* : Marc Rochat (VB-1002, E-Bike), Sophie Baumann (VB-1004, Mountain)

```sql
SELECT c.firstname, c.lastname, b.inventorynumber, b.biketype,
       r.startrental
FROM bikerental r
JOIN customer c ON c.customer_id = r.customer_id
JOIN bike b ON b.bike_id = r.bike_id
WHERE r.endrental IS NULL;
```

`WHERE r.endrental = NULL` ist falsch (liefert nie Zeilen) → −3 Punkte.

*`WHERE r.endrental = NULL` est faux (ne retourne jamais de lignes) → −3 points.*

## Aufgabe 4 / Exercice 4 (25 Punkte / points)

**4.1** – eigene Werte, ID frei wählbar (keine AUTO_INCREMENT-Spalte), alle NOT-NULL-Spalten müssen gefüllt sein.

*valeurs personnelles, ID libre (pas de AUTO_INCREMENT), toutes les colonnes NOT NULL doivent être remplies.*

```sql
INSERT INTO customer (customer_id, firstname, lastname,
                      address, mobilephone, zip, city)
VALUES (307, 'Max', 'Muster',
        'Sportstrasse 2', '079-9998877', '2540', 'Grenchen');
```

**4.2** – bike_id von VB-1005 ist 5 (direkt oder per Subquery).

*le bike_id de VB-1005 est 5 (directement ou via sous-requête).*

```sql
INSERT INTO bikerental (customer_id, bike_id,
                        startrental, startkmcounter)
VALUES (307, 5, CURDATE(), 310);

-- oder / ou
INSERT INTO bikerental (customer_id, bike_id,
                        startrental, startkmcounter)
SELECT 307, bike_id, CURDATE(), 310
FROM bike WHERE inventorynumber = 'VB-1005';
```

**4.3**

```sql
UPDATE bike SET color = 'Yellow' WHERE framenumber = 'FR200311';
```

**4.4** – nur die offene Ausleihe von Velo 2 ändern.

*ne modifier que la location ouverte du vélo 2.*

```sql
UPDATE bikerental
SET endrental = CURDATE(), endkmcounter = 2480, price = 150.00
WHERE bike_id = 2 AND endrental IS NULL;
```

`WHERE bike_id = 2` allein ist bei den aktuellen Daten korrekt, aber unsauber (würde bei mehreren Ausleihen alle ändern) → volle Punkte, Hinweis geben.

*`WHERE bike_id = 2` seul est correct avec les données actuelles, mais peu rigoureux → points complets, faire une remarque.*

**4.5**

```sql
DELETE FROM bikerepair
WHERE bike_id = 6 AND repairstart = '2025-08-11';

-- oder / ou
DELETE FROM bikerepair WHERE bikerepair_id = 405;
```

UPDATE/DELETE ohne WHERE → 0 Punkte.

*UPDATE/DELETE sans WHERE → 0 point.*

## Aufgabe 5 / Exercice 5 (30 Punkte / points)

**5.1 Berechtigungsmatrix / matrice d'autorisation** (S = SELECT, I = INSERT, U = UPDATE, D = DELETE)

| Tabelle / Table | Werkstatt / *atelier* | Verleihschalter / *guichet* | Buchhaltung / *comptabilité* |
|---|---|---|---|
| customer | – | S I U D | S |
| bike | S I U D | S | S |
| bikerental | – | S I U D | S |
| bikerepair | S I U D | – | S |

Bewertung: 12 Felder, je ~1 Punkt, +3 für Darstellung (Rollen/Tabellen als Achsen, Legende).

**5.2 DCL** – mit Rollen (empfohlen) oder direkt an Benutzer; beides gibt volle Punkte.

*avec des rôles (recommandé) ou directement aux utilisateurs ; les deux donnent tous les points.*

```sql
CREATE ROLE werkstatt;
CREATE ROLE verleihschalter;
CREATE ROLE buchhaltung;

-- Werkstatt / atelier
GRANT SELECT, INSERT, UPDATE, DELETE
  ON bikerental.bike TO werkstatt;
GRANT SELECT, INSERT, UPDATE, DELETE
  ON bikerental.bikerepair TO werkstatt;

-- Verleihschalter / guichet de location
GRANT SELECT, INSERT, UPDATE, DELETE
  ON bikerental.customer TO verleihschalter;
GRANT SELECT, INSERT, UPDATE, DELETE
  ON bikerental.bikerental TO verleihschalter;
GRANT SELECT
  ON bikerental.bike TO verleihschalter;

-- Buchhaltung / comptabilité
GRANT SELECT
  ON bikerental.* TO buchhaltung;

-- Benutzer anlegen und Rolle zuweisen
-- créer un utilisateur et attribuer le rôle
CREATE USER 'velomech'@'%' IDENTIFIED BY 'Geheim-123';
GRANT werkstatt TO 'velomech'@'%';
SET DEFAULT ROLE werkstatt FOR 'velomech'@'%';
```

`GRANT ALL PRIVILEGES` statt S/I/U/D bei «volle Rechte» ist ebenfalls korrekt.

*`GRANT ALL PRIVILEGES` au lieu de S/I/U/D pour « droits complets » est également correct.*

Bewertung: Werkstatt 5, Verleihschalter 5, Buchhaltung 3, korrekte Syntax/Objektnamen 2.
