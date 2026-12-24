-- Campus Lost and Found System
-- Table: lost_items
-- Sample contact details anonymized for public sharing.

CREATE DATABASE IF NOT EXISTS campus_lost_found;
USE campus_lost_found;

DROP TABLE IF EXISTS lost_items;
CREATE TABLE lost_items (
  id INT NOT NULL AUTO_INCREMENT,
  name VARCHAR(100) DEFAULT NULL,
  description TEXT,
  location VARCHAR(200) DEFAULT NULL,
  date VARCHAR(20) DEFAULT NULL,
  person VARCHAR(100) DEFAULT NULL,
  contact VARCHAR(100) DEFAULT NULL,
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO lost_items (name, description, location, date, person, contact)
VALUES ('bottle', 'black', 'near campus main gate', '02/03/2026', 'Sample User', '0000000000');
