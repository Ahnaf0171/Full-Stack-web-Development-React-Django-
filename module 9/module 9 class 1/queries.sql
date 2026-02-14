-- Active: 1735208023057@@127.0.0.1@3306@module9_class1
---all first_name(specific column) from employee table ---
SELECT first_name from employees

---all table (all column) from employee table ---
SELECT * FROM employees

---all table (all column) from employee table where salary is more than 60000  ---
SELECT * FROM employees where Salary > 60000;

---all table (all column) from employee table where salary is 60000 between 70000  ---
SELECT * FROM employees WHERE `Salary`>60000 and `Salary`<=70000

---all table (all column) from employee table where salary is heightest to lowest  ---
SELECT * FROM employees ORDER BY `Salary` desc; 

---insert a row name ahnaf  ---
    INSERT INTO employees(first_name,last_name,City,Phone,Email,Salary) VALUES
    ('Abdullah', 'Ahnaf', 'Dhaka', '0161234786', 'sdagjhsdfg@gmail.com', '95000');


    select * from employees

---Update salary = 150000 name = ahnaf  ---
UPDATE employees SET Salary = 150000 where last_name = 'Ahnaf'



---Update the table where id is more than 10 all salary will be 90k and city will be dhaka ---
UPDATE employees SET Salary = 100000, City = 'Dhaka' WHERE id > 15

---Delete a row whrer id= 20 ---
DELETE  FROM employees where id = 21

---koto joner salary 100k  ---
SELECT City, COUNT(*) AS total
FROM employees
WHERE Salary = 100000;

---koto joner salary 60k to 70k  ---
SELECT COUNT(*) as TOTAL FROM employees WHERE Salary> 60000 and Salary < 70000 

---jara dhaka thake tader slary avg  ---
SELECT AVG(Salary) as average FROM employees WHERE City = 'Dhaka'

---city wise slary avg  ---
SELECT city , AVG(Salary) FROM employees GROUP BY City

---city wise slary avg abr salary 70k er beshi hoite hoibo ---
SELECT City , AVG(Salary) As A_salary FROM employees GROUP BY City HAVING AVG(Salary) > 70000



--- sudhu city dekhte chai ---
select DISTINCT(City) from employees


SELECT City, COUNT(*) AS total_people
FROM Employees
GROUP BY City
ORDER BY total_people DESC;


