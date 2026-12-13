CREATE DATABASE ProductDb;
USE ProductDb;

CREATE TABLE users(
uid INT PRIMARY KEY IDENTITY(1,1),
name VARCHAR(100) NOT NULL,
address VARCHAR (100) NOT NULL
);
 CREATE TABLE products(
 pid INT PRIMARY KEY IDENTITY(1,1),
 name VARCHAR(100) NOT NULL,
 price DECIMAL (10,2)  NOT NULl CHECK(price>0)
 );

 CREATE TABLE orders(
 oid INT PRIMARY KEY IDENTITY(1,1),
 pid INT FOREIGN KEY REFERENCES products(pid),
 qty INT NOT NULL CHECK(qty>=0),
 price DECIMAL (10,2)NOT NULl CHECK(price>0)
 );

 CREATE TABLE carts(
 cid INT PRIMARY KEY IDENTITY(1,1),
 uid INT FOREIGN KEY REFERENCES users(uid),
 pid INT FOREIGN KEY REFERENCES products (pid),
 );


 INSERT INTO users(name,address) VALUES
('Aarav Sharma', 'Kathmandu'),
('Sita Thapa', 'Pokhara'),
('Rohan Gurung', 'Lalitpur'),
('Nisha Karki', 'Bhaktapur'),
('Bibek Shrestha', 'Chitwan');

SELECT * FROM users;

INSERT INTO products(name,price) VALUES
('Laptop', 75000.00),
('Mobile Phone', 25000.00),
('Headphones', 2500.00),
('Keyboard', 1500.00),
('Mouse', 800.00);

INSERT INTO orders(pid,qty,price)VALUES
(1,1, 75000.00),
(2,2,25000.00),
(3,3,2500.00),
(4,1, 1500.00);


INSERT INTO carts(uid, pid)
VALUES
(1, 2),
(1, 3),
(2, 1),
(3, 5);

SELECT * FROM products;
SELECT * FROM orders;
SELECT * FROM carts;



--set operation 
--syntas
--Query1 [set operation] Query 2
--show items that are either order or on cart
SELECT pid FROM orders
UNION
SELECT pid FROM carts;

SELECT pid FROM carts
INTERSECT
SELECT pid FROM orders;

--show  orders item that are not in cart
SELECT pid FROM orders
EXCEPT 
SELECT pid FROM carts;

--show ordered items that are not in cart for users1

SELECT pid FROM orders 
EXCEPT
SELECT pid FROM carts WHERE uid=1;

--show those product which are still not ordered

SELECT pid FROM products
EXCEPT
SELECT pid FROM orders;

-- show the products which are in cart but not ordered
SELECT pid FROM carts
EXCEPT
SELECT pid FROM orders; 