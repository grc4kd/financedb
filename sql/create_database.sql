-- Initial empty database created here
-- CREATE DATABASE finance.powerbi; -- Removed: database creation handled by init_database.sh

-- Create the database tables and schema in current database (finance schema)
CREATE SCHEMA IF NOT EXISTS finance;
SET search_path TO finance;

-- Create tables
CREATE TABLE accountobject (
    account_object_id SERIAL PRIMARY KEY,
    object_name       VARCHAR(100) NOT NULL UNIQUE,
    description       TEXT,
    created_at        TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE accountkey (
    account_key_id   SERIAL PRIMARY KEY,
    account_object_id INT NOT NULL REFERENCES accountobject(account_object_id),
    key_name         VARCHAR(50) NOT NULL,
    key_value        VARCHAR(100) NOT NULL,
    description      TEXT,
    created_at       TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (account_object_id, key_name, key_value)
);

CREATE TABLE account (
    account_id      SERIAL PRIMARY KEY,
    account_key_id  INT NOT NULL REFERENCES accountkey(account_key_id),
    account_number  VARCHAR(20) NOT NULL UNIQUE,
    account_name    VARCHAR(100) NOT NULL,
    account_type    VARCHAR(100) NOT NULL,
    status          CHAR(1) DEFAULT 'A',
    created_at      TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE invoice (
    invoice_id        BIGSERIAL PRIMARY KEY,
    invoice_number    VARCHAR(30) NOT NULL UNIQUE,
    account_id        INT NOT NULL REFERENCES account(account_id),
    issue_date        DATE NOT NULL,
    due_date          DATE NOT NULL,
    total_amount      NUMERIC(12,2) NOT NULL CHECK (total_amount >= 0),
    status            VARCHAR(20) DEFAULT 'Draft',
    created_at        TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_dates CHECK (due_date >= issue_date)
);

CREATE TABLE payment (
    payment_id        BIGSERIAL PRIMARY KEY,
    payment_number    VARCHAR(30) NOT NULL UNIQUE,
    account_id        INT NOT NULL REFERENCES account(account_id),
    payment_date      DATE NOT NULL,
    amount            NUMERIC(12,2) NOT NULL CHECK (amount > 0),
    method            VARCHAR(20) NOT NULL,
    reference         VARCHAR(100),
    created_at        TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE invoicedetails (
    invoice_detail_id BIGSERIAL PRIMARY KEY,
    invoice_id        BIGINT NOT NULL REFERENCES invoice(invoice_id) ON DELETE CASCADE,
    line_number       SMALLINT NOT NULL,
    description       VARCHAR(255) NOT NULL,
    quantity          NUMERIC(10,2) NOT NULL CHECK (quantity > 0),
    unit_price        NUMERIC(12,4) NOT NULL CHECK (unit_price >= 0),
    line_total        NUMERIC(12,2) NOT NULL CHECK (line_total >= 0),
    created_at        TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (invoice_id, line_number)
);

CREATE TABLE paymentdetails (
    payment_detail_id BIGSERIAL PRIMARY KEY,
    payment_id        BIGINT NOT NULL REFERENCES payment(payment_id) ON DELETE CASCADE,
    invoice_id        BIGINT REFERENCES invoice(invoice_id),
    applied_amount    NUMERIC(12,2) NOT NULL CHECK (applied_amount > 0),
    allocation_date   DATE NOT NULL DEFAULT CURRENT_DATE,
    created_at        TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes
CREATE INDEX idx_invoice_account ON invoice(account_id);
CREATE INDEX idx_payment_account ON payment(account_id);
CREATE INDEX idx_invoicedetails_invoice ON invoicedetails(invoice_id);
CREATE INDEX idx_paymentdetails_payment ON paymentdetails(payment_id);
CREATE INDEX idx_paymentdetails_invoice ON paymentdetails(invoice_id);
