-- Active: 1735208023057@@127.0.0.1@3306@pos
---hello world show---
SELECT "heloo world" as msg 
--- add 2+2 = 4 ---
SELECT 2+2 as sum

--- add 2+2 = 4, hello world show ---
SELECT "hello Ahnaf" as name, 2+2 as total

---variabel create---
SET @a = 10: SET @b= 50; SET @c= 100;

---add, divide, subtract, multi
SET @a= 100;
SET @b= 200;

SET @c = 300

SELECT @a+@b+@c as total;
SELECT @c-@a as sub;

SELECT @c*@a as multiply;
--- power, square-Root ---
SELECT POWER(@a,) AS POWER;
SELECT SQRT(@a) as root_value;

--- lower case---
SELECT LOWER("HEloo WORLD") as LOWER_CASE 

--- ################################ sql query from pos database ###############################--- 

---count all rows---
SELECT COUNT(*) FROM products

---sum total price---
SELECT SUM(price) from products

--- avarege of total products---
SELECT AVG(price) FROM products

----max price in product table ---

SELECT MAX(price) FROM products

----min price in product table ---

SELECT MIN(price) FROM products

select * from users

SELECT * from categories

---inner join---
SELECT u.firstName, c.name FROM users u join categories c ON u.id = c.user_id  

---left join---
SELECT u.firstName, c.name FROM users u  LEFT JOIN categories c ON u.id = c.user_id  

---right join---
SELECT u.id,u.firstName, c.name FROM users u  RIGHT JOIN categories c ON u.id = c.user_id

---Cross join---
SELECT u.firstName,u.`lastName`, c.name FROM users u  CROSS JOIN categories c ON u.id = c.user_id

SELECT * FROM users

---INSERT a row---
 INSERT INTO users (id,firstName,lastName,email, mobile , password, otp) VALUES
 (11,'Abdullah', 'Ahnaf', 'abc@gmail.com', '0739873','dfhgjs', '87987');


---delete--- 
DELETE FROM users WHERE id= 0

---update---
UPDATE users
 SET email = "abdullahahnaf@gmail.com" where firstName = 'Abdullah'