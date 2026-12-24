-- Campus Lost and Found System
-- Table: items

CREATE DATABASE IF NOT EXISTS campus_lost_found;
USE campus_lost_found;

DROP TABLE IF EXISTS items;
CREATE TABLE items (
  id INT NOT NULL AUTO_INCREMENT,
  item_type VARCHAR(20) NOT NULL,
  name VARCHAR(100) NOT NULL,
  description TEXT,
  location VARCHAR(150) DEFAULT NULL,
  date VARCHAR(20) DEFAULT NULL,
  person VARCHAR(100) DEFAULT NULL,
  contact VARCHAR(30) DEFAULT NULL,
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
