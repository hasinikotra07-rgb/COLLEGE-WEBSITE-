CREATE DATABASE IF NOT EXISTS college_website;
USE college_website;

-- ADMIN
CREATE TABLE admin (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50),
  password VARCHAR(50)
);

INSERT INTO admin (username, password)
VALUES ('admin', 'admin123');

-- FACULTY
CREATE TABLE faculty (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100),
  branch VARCHAR(50),
  username VARCHAR(50),
  password VARCHAR(50)
);

-- HOD
CREATE TABLE hod (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100),
  branch VARCHAR(50),
  username VARCHAR(50),
  password VARCHAR(50)
);

-- STUDENTS
CREATE TABLE students (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100),
  pin VARCHAR(20),
  branch VARCHAR(20),
  year VARCHAR(10)
);