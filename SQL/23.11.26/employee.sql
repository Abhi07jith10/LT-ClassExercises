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

-- between,and,or,in,orderby,limit
-- display all the coloumns and employee records
select * from employees;
-- display name and salaries of all employees
select name,salary from employees;
-- display employees aged over 25
select * from employees where age>25;
-- display the employees work in pythond dept
select *from employees where department="Python";
-- display the employees who live in kochi or calicut
select * from employees  where place in ("Kochi","Calicut");
-- display employees who are inactive now
select *from employees where is_active=False;
-- display the 3 employees with highest experience 
select *from employees order by experience desc limit 3;
-- display the two guys who joined recently
select *from employees order by joining_date desc limit 2;
-- display the department coloumn disctinctly
select distinct department from employees;

-- display the total number of employees
select count(*) from employees;
-- display the avg salary of the company
select cast(avg(salary) as unsigned )from employees;
-- display the total salary paid by the company
select sum(salary) from employees;
-- display teh avg salary of employees from dept python
select avg(salary) from employees where department="Python"
-- display the count of employees who are in dept IT and aged between 27 to 30
select count(*) from employees where department ="IT" and age between 27 and 30
-- display the maximum age where department in HR
select max(age) from employees where department= "HR";
-- display the minimum slary from the company paid
select min(salary) from employees;

