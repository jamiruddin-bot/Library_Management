-- Run this file once in MySQL Workbench before starting the program.
CREATE DATABASE IF NOT EXISTS community_library;

USE community_library;

CREATE TABLE IF NOT EXISTS books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title   VARCHAR(200) NOT NULL,
    author  VARCHAR(100) NOT NULL,
    status  ENUM('Available', 'Borrowed') NOT NULL DEFAULT 'Available'
);
