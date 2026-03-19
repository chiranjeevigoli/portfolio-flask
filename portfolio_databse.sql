create database Portfolio;
use Portfolio;

create table info (
id int auto_increment PRIMARY KEY,
user_name varchar(100),
email varchar(100),
contact_number numeric,
message text);

select * from info;