-- activar claves foráneas
PRAGMA foreign_keys = ON;

-------------------------------------------------
-- CUSTOMERS
-------------------------------------------------

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    first_name TEXT,
    last_name TEXT,
    email TEXT,
    country TEXT,
    signup_date DATE,
    acquisition_channel TEXT
);

-------------------------------------------------
-- PRODUCTS
-------------------------------------------------

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    price REAL,
    cost REAL
);

-------------------------------------------------
-- MARKETING CAMPAIGNS
-------------------------------------------------

CREATE TABLE marketing_campaigns (
    campaign_id INTEGER PRIMARY KEY,
    channel TEXT,
    country TEXT,
    budget REAL,
    start_date DATE,
    end_date DATE
);

-------------------------------------------------
-- ORDERS
-------------------------------------------------

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    country TEXT,
    marketing_channel TEXT,
    total_amount REAL,

    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
);

-------------------------------------------------
-- ORDER ITEMS
-------------------------------------------------

CREATE TABLE order_items (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    price REAL,

    FOREIGN KEY (order_id)
        REFERENCES orders(order_id),

    FOREIGN KEY (product_id)
        REFERENCES products(product_id)
);