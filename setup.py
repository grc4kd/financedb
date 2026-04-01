from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("LICENSE", "r", encoding="utf-8") as fh:
    license_text = fh.read()

setup(
    name="powerbiclone",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A brief description of your project",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/powerbiclone",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.13",
    install_requires=[
        "jupyterlab>=4.5.6",
        "matplotlib>=3.10.8",
        "mssql-python>=1.4.0",
        "pandas>=3.0.1",
        "psycopg2-binary>=2.9.11",
        "pyodbc>=5.3.0",
        "python-dotenv>=1.2.2",
        "ruff>=0.15.8",
        "seaborn>=0.13.2",
        "sqlalchemy>=2.0.48",
    ],
    extras_require={
        "dev": [
            "pytest>=9.0.2",
            "ruff>=0.15.8",
        ],
    },
)
