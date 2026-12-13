CREATE DATABASE AlbumDb;
USE AlbumDb;

CREATE TABLE users(
uid INT PRIMARY KEY IDENTITY(1,1),
name VARCHAR(100)
);

CREATE TABLE singers(
sid INT PRIMARY KEY IDENTITY(1,1),
singer_name VARCHAR(100)
);

CREATE TABLE albums(
aid INT PRIMARY KEY IDENTITY(1,1),
title VARCHAR(100) NOT NULL,
released_year DATE
);


CREATE TABLE purchases(
pid INT PRIMARY KEY IDENTITY(1,1),
uid INT FOREIGN KEY REFERENCES users (uid),
aid INT FOREIGN KEY REFERENCES albums(aid),
purchased_amount DECIMAL(10,2),
purchased_date DATE
);

INSERT INTO users(name) VALUES
('Ram'),
('Sita'),
('Hari'),
('Rita');

INSERT INTO singers(singer_name) VALUES
('Arijit Singh'),
('Lata Mangeshkar'),
('Shreya Ghoshal'),
('Atif Aslam'),
('Sonu Nigam');

INSERT INTO albums(title,released_year) VALUES
('Love Aaj Kal', '2020-01-01'),
('Aashiqui 2 Hits', '2013-05-15'),
('Shreya Gold Songs', '2018-06-20'),
('Atif Romantic Hits', '2019-09-12'),
('Sonu Classics','2017-07-10');


INSERT INTO purchases(uid,aid,purchased_amount,purchased_date) VALUES
(1,3,20.2,'2026-06-2');


SELECT * FROM singers;
SELECT * FROM users;
SELECT * FROM albums;
SELECT * FROM purchases;


--ordered by
SELECT title FROM albums ORDER BY title DESC;


--VIEW
CREATE VIEW latest_data AS
SELECT DISTINCT title,released_year
FROM albums;


SELECT DB_NAME();
SELECT * FROM albums;
SELECT * FROM latest_data;
 
