DROP DATABASE IF EXISTS `sql_university`;
CREATE DATABASE `sql_university`;
USE `sql_university`;
CREATE DATABASE speech_db;
USE speech_db;

CREATE TABLE recognized_speech (
    id INT AUTO_INCREMENT PRIMARY KEY,
    text TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
