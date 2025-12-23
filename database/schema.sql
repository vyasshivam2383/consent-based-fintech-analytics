--------------------------------------------------
-- USERS
--------------------------------------------------
CREATE TABLE users (
    user_id NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    full_name VARCHAR2(100) NOT NULL,
    age NUMBER,
    city VARCHAR2(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

--------------------------------------------------
-- BANK ACCOUNTS
--------------------------------------------------
CREATE TABLE bank_accounts (
    account_id NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id NUMBER NOT NULL,
    bank_name VARCHAR2(100),
    account_type VARCHAR2(50),
    account_open_date DATE,
    CONSTRAINT fk_user
        FOREIGN KEY (user_id)
        REFERENCES users(user_id)
);

--------------------------------------------------
-- TRANSACTIONS
--------------------------------------------------
CREATE TABLE transactions (
    txn_id NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    account_id NUMBER NOT NULL,
    txn_date DATE NOT NULL,
    description VARCHAR2(255),
    amount NUMBER(12,2) NOT NULL,
    txn_type VARCHAR2(10),
    category VARCHAR2(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_account
        FOREIGN KEY (account_id)
        REFERENCES bank_accounts(account_id)
);

--------------------------------------------------
-- INDEXES
--------------------------------------------------
CREATE INDEX idx_txn_date ON transactions(txn_date);
CREATE INDEX idx_txn_category ON transactions(category);
CREATE INDEX idx_user_city ON users(city);

--------------------------------------------------
-- SAMPLE DATA
--------------------------------------------------
INSERT INTO users (full_name, age, city)
VALUES ('Rahul Mehta', 29, 'Ahmedabad');

INSERT INTO users (full_name, age, city)
VALUES ('Ankit Shah', 35, 'Ahmedabad');

INSERT INTO bank_accounts (user_id, bank_name, account_type, account_open_date)
VALUES (1, 'HDFC Bank', 'Savings', DATE '2018-06-10');

INSERT INTO bank_accounts (user_id, bank_name, account_type, account_open_date)
VALUES (1, 'ICICI Bank', 'Savings', DATE '2020-01-15');

INSERT INTO bank_accounts (user_id, bank_name, account_type, account_open_date)
VALUES (2, 'Axis Bank', 'Savings', DATE '2016-03-22');

INSERT INTO transactions (account_id, txn_date, description, amount, txn_type, category)
VALUES (1, DATE '2024-01-01', 'Salary Credit', 60000, 'CREDIT', 'Salary');

INSERT INTO transactions (account_id, txn_date, description, amount, txn_type, category)
VALUES (1, DATE '2024-01-05', 'House Rent', 18000, 'DEBIT', 'Rent');

INSERT INTO transactions (account_id, txn_date, description, amount, txn_type, category)
VALUES (1, DATE '2024-01-10', 'Groceries', 4500, 'DEBIT', 'Groceries');

INSERT INTO transactions (account_id, txn_date, description, amount, txn_type, category)
VALUES (2, DATE '2024-01-20', 'Trading Profit', 12000, 'CREDIT', 'Trading');

INSERT INTO transactions (account_id, txn_date, description, amount, txn_type, category)
VALUES (3, DATE '2024-01-18', 'Mutual Fund SIP', 15000, 'DEBIT', 'Investment');

COMMIT;
