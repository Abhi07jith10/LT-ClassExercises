create database company_django;
use company_django;
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    age INT CHECK (age > 18),
    department ENUM('Data Science', 'HR', 'IT', 'Python'),
    salary DECIMAL(10,2),
    experience INT NOT NULL,
    place VARCHAR(50) NOT NULL,
    joining_date DATE,
    is_active BOOLEAN DEFAULT TRUE
);
INSERT INTO employees
(name, age, department, salary, experience, place, joining_date, is_active)
VALUES
('Arun Kumar', 28, 'IT', 55000.00, 4, 'Trivandrum', '2022-03-15', TRUE),
('Meera Nair', 32, 'HR', 48000.00, 7, 'Kochi', '2019-07-01', TRUE),
('Rahul Das', 26, 'Data Science', 72000.00, 3, 'Bangalore', '2023-01-10', TRUE),
('Sneha Pillai', 30, 'Python', 65000.00, 5, 'Trivandrum', '2021-09-20', FALSE);

-- display employees aged over 25
select * FROM employees where age>25
-- display the employees work in pythond dept
SELECT * FROM employees where department="Python"