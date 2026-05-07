-- students_table.sql ----

CREATE DATABASE student_db;

USE student_db;

CREATE TABLE students (
    id INT,
    name VARCHAR(50),
    surname VARCHAR(50),
    course VARCHAR(50),
    grade CHAR,
    marks INT
);