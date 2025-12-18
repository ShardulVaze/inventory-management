CREATE TABLE users(
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role VARCHAR(20) CHECK (role in ('admin','staff'))


);

CREATE TABLE Categories(
    category_id SERIAL PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL,

);


CREATE TABLE Products(
    product_id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    category_id INT REFERENCES Categories(category_id),
    price NUMERIC(10,2) CHECK (price > 0)

);

CREATE TABLE