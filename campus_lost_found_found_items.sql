-- Campus Lost and Found System
-- Table: found_items
-- Sample contact details anonymized for public sharing.

CREATE DATABASE IF NOT EXISTS campus_lost_found;
USE campus_lost_found;

DROP TABLE IF EXISTS found_items;
CREATE TABLE found_items (
  id INT NOT NULL AUTO_INCREMENT,
  name VARCHAR(100) DEFAULT NULL,
  description TEXT,
  location VARCHAR(200) DEFAULT NULL,
  date VARCHAR(20) DEFAULT NULL,
  person VARCHAR(100) DEFAULT NULL,
  contact VARCHAR(100) DEFAULT NULL,
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO found_items (name, description, location, date, person, contact)
VALUES ('apple', 'red', 'on tree', '03/02/2030', 'Sample User', '0000000000');
