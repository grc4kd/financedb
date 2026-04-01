# Makefile for powerbiclone project

.PHONY: help install test lint format clean docs

help:
	@echo "Available commands:"
	@echo "  install    - Install the package in development mode"
	@echo "  test       - Run tests"
	@echo "  lint       - Run linters"
	@echo "  format     - Format code with black and ruff"
	@echo "  clean      - Remove generated files"
	@echo "  docs       - Build documentation"

install:
	pip install -e .

test:
	PYTHONPATH=. pytest tests/

lint:
	ruff check .
	flake8 . --ignore=E501 --exclude=.ipynb_checkpoints,.venv,__pycache__
	mypy --explicit-package-bases .

format:
	black . --target-version py313
	ruff check . --fix

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .pytest_cache
	rm -rf .ruff_cache
	rm -rf dist/
	rm -rf build/
	rm -rf *.egg-info/

docs:
	sphinx-build -b html docs/ docs/_build/
