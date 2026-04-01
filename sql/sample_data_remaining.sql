-- Sample data for remaining tables
-- This file should be run after sample_data.sql

-- Insert account types into AccountObject table
INSERT INTO finance.accountobject (object_name, description) VALUES 
('Account Type', 'Account type classification'),
('Department', 'Department classification'),
('Project', 'Project classification');

-- Insert account keys for different account types
INSERT INTO finance.accountkey (account_object_id, key_name, key_value, description) VALUES 
(1, 'Type', 'Customer', 'Customer account'),
(1, 'Type', 'Vendor', 'Vendor account'),
(1, 'Type', 'Internal', 'Internal account'),
(2, 'Department', 'Sales', 'Sales department'),
(2, 'Department', 'Marketing', 'Marketing department'),
(3, 'Project', 'Project A', 'Project A'),
(3, 'Project', 'Project B', 'Project B');

-- Insert accounts with proper structure
INSERT INTO finance.account (account_key_id, account_number, account_name, status, account_type) VALUES 
(1, 'CUST001', 'Acme Corporation', 'A', 'Customer'),
(2, 'VEND001', 'Globex Inc', 'A', 'Vendor'),
(3, 'INT001', 'Internal Operations', 'A', 'Internal'),
(4, 'DEPT001', 'Sales Department', 'A', 'Department'),
(5, 'DEPT002', 'Marketing Department', 'A', 'Department'),
(6, 'PROJ001', 'Project Alpha', 'A', 'Project'),
(7, 'PROJ002', 'Project Beta', 'A', 'Project');

-- Insert invoices with correct column names
INSERT INTO finance.invoice (account_id, invoice_number, issue_date, due_date, total_amount, status) VALUES 
(1, 'INV-001', '2023-01-15', '2023-02-15', 1500.00, 'Paid'),
(2, 'INV-002', '2023-01-20', '2023-02-20', 2300.00, 'Open'),
(3, 'INV-003', '2023-02-01', '2023-03-01', 1200.00, 'Paid'),
(4, 'INV-004', '2023-02-10', '2023-03-10', 3500.00, 'Open'),
(5, 'INV-005', '2023-02-15', '2023-03-15', 1800.00, 'Paid');

-- Insert invoice details
INSERT INTO finance.invoicedetails (invoice_id, line_number, description, quantity, unit_price, line_total) VALUES 
(1, 1, 'Product A', 10, 150.00, 1500.00),
(2, 1, 'Product B', 5, 460.00, 2300.00),
(3, 1, 'Product C', 8, 150.00, 1200.00),
(4, 1, 'Product D', 2, 1750.00, 3500.00),
(5, 1, 'Product E', 6, 300.00, 1800.00);

-- Insert payments with correct column names
INSERT INTO finance.payment (account_id, payment_number, payment_date, amount, method) VALUES 
(1, 'PAY-001', '2023-01-20', 1500.00, 'CreditCard'),
(3, 'PAY-002', '2023-02-05', 1200.00, 'Wire'),
(5, 'PAY-003', '2023-02-20', 1800.00, 'Check');

-- Insert payment details
INSERT INTO finance.paymentdetails (payment_id, invoice_id, applied_amount) VALUES 
(1, 1, 1500.00),
(2, 3, 1200.00),
(3, 5, 1800.00);

-- Insert additional invoices with correct column names
INSERT INTO finance.invoice (account_id, invoice_number, issue_date, due_date, total_amount, status) VALUES 
(2, 'INV-006', '2023-03-01', '2023-04-01', 2100.00, 'Open'),
(6, 'INV-007', '2023-03-05', '2023-04-05', 3200.00, 'Paid'),
(7, 'INV-008', '2023-03-10', '2023-04-10', 1900.00, 'Open');

-- Insert additional invoice details
INSERT INTO finance.invoicedetails (invoice_id, line_number, description, quantity, unit_price, line_total) VALUES 
(6, 1, 'Product F', 7, 300.00, 2100.00),
(7, 1, 'Product G', 4, 800.00, 3200.00),
(8, 1, 'Product H', 5, 380.00, 1900.00);

-- Insert additional payments with correct column names
INSERT INTO finance.payment (account_id, payment_number, payment_date, amount, method) VALUES 
(2, 'PAY-004', '2023-03-15', 2100.00, 'CreditCard'),
(6, 'PAY-005', '2023-03-20', 3200.00, 'Wire'),
(7, 'PAY-006', '2023-03-25', 1900.00, 'Check');

-- Insert additional payment details
INSERT INTO finance.paymentdetails (payment_id, invoice_id, applied_amount) VALUES 
(4, 6, 2100.00),
(5, 7, 3200.00),
(6, 8, 1900.00);
