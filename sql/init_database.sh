#!/bin/bash

# Script to initialize the database and insert sample data
# This script is designed to work with PostgreSQL

# Set default database name
DB_NAME="${1:-powerbi}"

# Use environment variables for database connection parameters
PGHOST="${PGHOST:-localhost}"
PGUSER="${PGUSER:-postgres}"
PGPASSWORD="${PGPASSWORD:-}"

# Construct connection string
export PGPASSWORD

# Check if psql is available
if ! command -v psql &>/dev/null; then
  echo "Error: psql command not found. Please install PostgreSQL client."
  exit 1
fi

# Check if database exists, create if it doesn't
echo "Checking if database '$DB_NAME' exists..."
if ! psql -h "$PGHOST" -U "$PGUSER" -lqt &>/dev/null | grep -q "^$DB_NAME|"; then
  echo "Database '$DB_NAME' does not exist. Creating it..."
  createdb -h "$PGHOST" -U "$PGUSER" "$DB_NAME"
  echo "Database '$DB_NAME' created successfully."
else
  echo "Database '$DB_NAME' already exists."
fi

# Simple verification check
echo "Performing database connection verification..."
if ! psql -h "$PGHOST" -U "$PGUSER" -d "$DB_NAME" -c "SELECT 1;" &>/dev/null; then
  echo "Error: Failed to connect to database '$DB_NAME'"
  exit 1
fi

echo "Database connection verified successfully."

# Execute the schema creation
echo "Creating database schema and tables..."
if ! psql -h "$PGHOST" -U "$PGUSER" -d "$DB_NAME" -f "create_database.sql"; then
  echo "Error: Failed to create database schema"
  exit 1
fi

# Insert sample data
echo "Inserting sample data..."
if ! psql -h "$PGHOST" -U "$PGUSER" -d "$DB_NAME" -f "sample_data.sql"; then
  echo "Error: Failed to insert sample data"
  exit 1
fi

# Insert remaining sample data
echo "Inserting remaining sample data..."
if ! psql -h "$PGHOST" -U "$PGUSER" -d "$DB_NAME" -f "sample_data_remaining.sql"; then
  echo "Error: Failed to insert remaining sample data"
  exit 1
fi

echo "All sample data inserted successfully into database '$DB_NAME'"
