CREATE DATABASE attendance_system;

USE attendance_system;

CREATE TABLE attendance (
    student_id INT PRIMARY KEY,
    name VARCHAR(50),
    total_classes INT,
    attended_classes INT,
    percentage FLOAT,
    status VARCHAR(20)
);