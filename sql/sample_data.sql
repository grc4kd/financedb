-- Ensure the finance schema and accountobject table exist before running this script
-- This script inserts sample data into the accountobject table in the finance schema

-- Set search_path to finance schema
SET search_path TO finance;

-- Sample data for AccountObject table
INSERT INTO finance.accountobject (object_name, description, created_at) VALUES
('Sales Department', 'Revenue generating department responsible for sales operations and customer acquisition', '2023-01-15 09:30:00'),
('Marketing Division', 'Branding and promotional activities for product awareness and customer engagement', '2023-02-20 14:15:00'),
('Research & Development', 'Innovation and product development activities for new solutions', '2023-03-10 11:45:00'),
('Customer Support', 'Help desk and client service functions', '2023-04-05 16:20:00'),
('Human Resources', 'Staff recruitment, training, and employee relations', '2023-05-12 10:00:00'),
('Finance & Accounting', 'Financial management and accounting functions', '2023-06-18 13:30:00'),
('Information Technology', 'IT infrastructure and software support', '2023-07-22 08:45:00'),
('Operations Management', 'Day-to-day business operations and production', '2023-08-30 15:10:00'),
('Quality Assurance', 'Product and service quality control processes', '2023-09-25 12:00:00'),
('Legal Department', 'Corporate legal and compliance functions', '2023-10-15 09:15:00');
