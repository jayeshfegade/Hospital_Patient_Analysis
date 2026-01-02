CREATE DATABASE hospital_db;
USE hospital_db;
CREATE TABLE patients (
    Patient_ID INT,
    Age INT,
    Gender VARCHAR(10),
    `Condition` VARCHAR(50),
    `Procedure` VARCHAR(50),
    Cost INT,
    Length_of_Stay INT,
    Readmission VARCHAR(10),
    Outcome VARCHAR(20),
    Satisfaction INT
);
SHOW TABLES;
SELECT * FROM patients LIMIT 5;
