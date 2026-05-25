CREATE TABLE users(
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    email VARCHAR(100),
    password VARCHAR(255),
    role VARCHAR(20)
);

CREATE TABLE items(
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(100),
    description TEXT,
    category VARCHAR(50),
    status VARCHAR(20),
    image VARCHAR(255),
    location VARCHAR(100),
    date DATE,
    user_id INT
);

CREATE TABLE claims(
    id INT PRIMARY KEY AUTO_INCREMENT,
    item_id INT,
    claimant_id INT,
    message TEXT,
    status VARCHAR(20)
);