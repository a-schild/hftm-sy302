-- --------------------------------------------------------
-- SY302 Datenbanken - SQL-Test (Variante B)
-- Datenbank eines Veloverleihs / Base de donnees d'une location de velos
-- MariaDB / MySQL
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;

DROP DATABASE IF EXISTS `bikerental`;
CREATE DATABASE IF NOT EXISTS `bikerental` /*!40100 DEFAULT CHARACTER SET utf8mb4 */;
USE `bikerental`;

-- ------------------------------------------------ customer
DROP TABLE IF EXISTS `customer`;
CREATE TABLE IF NOT EXISTS `customer` (
  `customer_id` int(11) NOT NULL,
  `firstname` varchar(30) NOT NULL,
  `lastname` varchar(30) NOT NULL,
  `address` varchar(30) DEFAULT NULL,
  `mobilephone` varchar(15) NOT NULL,
  `zip` varchar(10) NOT NULL,
  `city` varchar(30) NOT NULL,
  PRIMARY KEY (`customer_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO `customer` (`customer_id`, `firstname`, `lastname`, `address`, `mobilephone`, `zip`, `city`) VALUES
	(301, 'Laura', 'Meier', 'Bahnhofstrasse 12', '079-1112233', '2540', 'Grenchen'),
	(302, 'Lucas', 'Favre', 'Rue du Lac 5', '078-2223344', '2000', 'Neuchatel'),
	(303, 'Nina', 'Keller', 'Hauptgasse 7', '076-3334455', '4500', 'Solothurn'),
	(304, 'Marc', 'Rochat', 'Rue Centrale 18', '079-4445566', '2502', 'Biel/Bienne'),
	(305, 'Sophie', 'Baumann', 'Dorfstrasse 3', '077-5556677', '3400', 'Burgdorf'),
	(306, 'Thomas', 'Girard', 'Chemin Vert 9', '078-6667788', '1700', 'Fribourg');

-- ------------------------------------------------ bike
DROP TABLE IF EXISTS `bike`;
CREATE TABLE IF NOT EXISTS `bike` (
  `bike_id` int(11) NOT NULL,
  `framenumber` varchar(20) NOT NULL,
  `biketype` varchar(20) DEFAULT NULL,
  `brand` varchar(20) DEFAULT NULL,
  `color` varchar(20) DEFAULT NULL,
  `inventorynumber` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`bike_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO `bike` (`bike_id`, `framenumber`, `biketype`, `brand`, `color`, `inventorynumber`) VALUES
	(1, 'FR100201', 'E-Bike', 'Flyer', 'Black', 'VB-1001'),
	(2, 'FR100202', 'E-Bike', 'Flyer', 'Grey', 'VB-1002'),
	(3, 'FR200310', 'City', 'Villiger', 'Green', 'VB-1003'),
	(4, 'FR300420', 'Mountain', 'Scott', 'Red', 'VB-1004'),
	(5, 'FR100203', 'E-Bike', 'Stromer', 'Black', 'VB-1005'),
	(6, 'FR200311', 'City', 'Villiger', 'White', 'VB-1006'),
	(7, 'FR300421', 'Mountain', 'Scott', 'Blue', 'VB-1007'),
	(8, 'FR100204', 'E-Bike', 'Stromer', 'Grey', 'VB-1008');

-- ------------------------------------------------ bikerental
DROP TABLE IF EXISTS `bikerental`;
CREATE TABLE IF NOT EXISTS `bikerental` (
  `customer_id` int(11) NOT NULL,
  `bike_id` int(11) NOT NULL,
  `startrental` date NOT NULL,
  `endrental` date DEFAULT NULL,
  `startkmcounter` int(11) DEFAULT NULL,
  `endkmcounter` int(11) DEFAULT NULL,
  `price` decimal(8,2) DEFAULT NULL,
  `remarks` varchar(4096) DEFAULT NULL,
  PRIMARY KEY (`customer_id`,`bike_id`,`startrental`),
  KEY `fk_bikerental_bike` (`bike_id`),
  CONSTRAINT `fk_bikerental_customer` FOREIGN KEY (`customer_id`) REFERENCES `customer` (`customer_id`),
  CONSTRAINT `fk_bikerental_bike` FOREIGN KEY (`bike_id`) REFERENCES `bike` (`bike_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO `bikerental` (`customer_id`, `bike_id`, `startrental`, `endrental`, `startkmcounter`, `endkmcounter`, `price`, `remarks`) VALUES
	(301, 1, '2025-06-02', '2025-06-04', 1200, 1310, 90.00, NULL),
	(302, 3, '2025-06-07', '2025-06-07', 540, 565, 25.00, NULL),
	(302, 1, '2025-06-14', '2025-06-15', 1310, 1390, 60.00, 'Battery charger missing'),
	(303, 4, '2025-07-01', '2025-07-05', 800, 950, 120.00, 'Muddy, needs cleaning'),
	(304, 2, '2025-07-10', NULL, 2300, NULL, NULL, NULL),
	(305, 4, '2025-07-12', NULL, 950, NULL, NULL, NULL),
	(306, 1, '2025-07-20', '2025-07-21', 1390, 1450, 60.00, NULL),
	(303, 3, '2025-08-03', '2025-08-05', 565, 610, 50.00, NULL);

-- ------------------------------------------------ bikerepair
DROP TABLE IF EXISTS `bikerepair`;
CREATE TABLE IF NOT EXISTS `bikerepair` (
  `bikerepair_id` int(11) NOT NULL,
  `bike_id` int(11) NOT NULL,
  `repairstart` date NOT NULL,
  `repairend` date DEFAULT NULL,
  `repaircosts` decimal(8,2) DEFAULT NULL,
  `warrantyrepair` tinyint(1) DEFAULT NULL,
  `repairreason` varchar(4096) DEFAULT NULL,
  PRIMARY KEY (`bikerepair_id`,`bike_id`),
  KEY `fk_bikerepair_bike` (`bike_id`),
  CONSTRAINT `fk_bikerepair_bike` FOREIGN KEY (`bike_id`) REFERENCES `bike` (`bike_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO `bikerepair` (`bikerepair_id`, `bike_id`, `repairstart`, `repairend`, `repaircosts`, `warrantyrepair`, `repairreason`) VALUES
	(401, 1, '2025-05-20', '2025-05-22', 80.00, 0, 'Annual service'),
	(402, 2, '2025-04-10', '2025-04-18', NULL, 1, 'Motor replaced (warranty)'),
	(403, 4, '2025-07-06', '2025-07-08', 145.50, 0, 'Brake pads and chain'),
	(404, 3, '2025-05-02', '2025-05-03', 35.00, 0, 'Flat tyre'),
	(405, 6, '2025-08-11', NULL, NULL, 0, 'Gear shifter check');

/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
