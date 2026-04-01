# Agent Development Guidelines

## Build, Lint, Test Commands

### Build Commands
```bash
# Install dependencies
pip install -r requirements.txt 2>/dev/null || pip install -e .

# Install package in development mode (recommended)
pip install -e .

# Run database loading script
python load_records.py

# Generate reports (with connection string)
python -c "from reports.scripts.account_yoy_summary import load_account_yoy_summary_data; load_account_yoy_summary_data('connection_string')"

# Seed database with sample data
python seed_database.py

# Export database to CSV
python export_database.py
```

### Lint and Format Commands
```bash
# Run ruff linter (Python)
ruff check .

# Run ruff with auto-fix
ruff check . --fix

# Run black formatter
black .

# Run flake8 (with exclusions)
flake8 . --ignore=E501 --exclude=.ipynb_checkpoints,.venv,__pycache__

# Run mypy type checker
mypy --explicit-package-bases .

# Run all linters (via Makefile)
make lint

# Format all code (via Makefile)
make format
```

### Test Commands
```bash
# Run all pytest tests
pytest

# Run all tests with coverage
pytest --cov=.

# Run tests with detailed output
pytest -v

# Run a single test file
pytest tests/test_data_loader.py

# Run a specific test function
pytest tests/test_data_loader.py::test_load_data_from_query_with_logging_success

# Run tests matching a pattern
pytest -k "database"

# Run with pytest-mock
pytest --tb=short
```

### Makefile Commands
```bash
# Install package
make install

# Run tests
make test

# Build documentation
make docs

# Clean generated files
make clean
```

## Code Style Guidelines

### Python Style
- Use PEP 8 style guide
- Use ruff and black for automatic formatting
- Maximum line length: 88 characters (PEP 8)
- Python version: >=3.13 (from `.python-version`)

### Imports
- Standard library imports first
- Third-party imports second (e.g., pandas, sqlalchemy)
- Local imports third (e.g., `from models.Account import Account`)
- Use `import *` only when necessary
- Group imports by type with blank line between sections

### Naming Conventions
- Variables: snake_case
- Functions: snake_case
- Classes: PascalCase (e.g., `Account`, `Invoice`)
- Constants: UPPER_CASE
- Private methods/vars: _private_method
- Database tables: lowercase singular (e.g., `account`, not `accounts`)

### Error Handling
- Use specific exception types (e.g., `SQLAlchemyError`, `ValueError`)
- Log errors with meaningful messages using `logger.error()`
- Use try/except blocks for database operations
- Always call `engine.dispose()` in finally blocks after database operations
- Handle both `SQLAlchemyError` and generic `Exception`

### Type Hints
- Use type hints for all function signatures
- Use `from typing import X` for complex types (Tuple, Dict, etc.)
- Example: `def load_data(query: str, params: Tuple = ()) -> pd.DataFrame:`
- Run mypy for type checking: `mypy --explicit-package-bases .`

### Documentation
- All functions must have docstrings
- Use Google-style docstrings (ArgStyle, Returns, Raises)
- Class docstrings should explain purpose, attributes, and table conventions
- Document SQL query behavior and connection string handling
- Document environment variable requirements

### Database Conventions
- Use SQLAlchemy ORM for database operations
- Support both PostgreSQL and MSSQL (see `database_config.py`)
- Use connection strings from environment variables
- Properly dispose of engines in finally blocks
- For MSSQL: use `mssql+pyodbc` driver with ODBC Driver 18
- For PostgreSQL: use `postgresql` driver

### Testing Guidelines
- Test all public functions with pytest
- Use `unittest.mock` for mocking database connections
- Mock `create_db_engine` and `pd.read_sql` in tests
- Test both success and failure cases
- Use parameterized tests where appropriate
- Maintain 80%+ code coverage
- Tests located in `tests/` directory

## Project Structure
```
powerbiclone/
├── models/           # SQLAlchemy ORM models (Account, Invoice, Payment, etc.)
├── reports/          # Report scripts and query generators
│   └── scripts/      # Individual report scripts
├── tests/            # Unit tests
├── docs/             # Documentation source
├── json_templates/   # JSON templates for data generation
├── seed_database.py  # Database seeding script
├── load_records.py   # Load database records script
├── export_database.py # Export database to CSV
└── database_config.py # Database connection configuration
```

## Configuration
- Database credentials via environment variables: `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`, `DB_NAME`
- Database type: `DB_TYPE` (mssql or postgresql, default: mssql)
- Use `database_config.py` for connection string generation