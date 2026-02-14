-- Active: 1735208023057@@127.0.0.1@3306@practice1
CREATE TABLE employees (
 id BIGINT AUTO_INCREMENT PRIMARY KEY,
 name VARCHAR(100),
 city VARCHAR(100),
 designation VARCHAR(100),
 salary decimal(10,2)
 )

DROP TABLE employees