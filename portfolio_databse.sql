create database Portfolio;
use Portfolio;

create table info (
id int auto_increment PRIMARY KEY,
user_name varchar(100),
email varchar(100),
contact_number numeric,
message text);

create table projects(
id int auto_increment PRIMARY KEY,
title varchar(100),
description text,
link varchar(255)
);

INSERT INTO projects(title, description, link) VALUES
('Portfolio Website', 'Built using Flask and MySQL', '#'),
('WebScraping COVID-19 details', 'Built using Python, requests, Beautifulsoup', '#'),
('BlindReader device', 'A RaspberryPi based text to speech assistive device built using Python, Google api, OCR', '#');

select * from info;


