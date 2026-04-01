import os
import sys

# Add the project root directory to Python path
sys.path.insert(0, os.path.abspath(".."))

# Existing content...
project = "powerbiclone"
extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.viewcode",
    "sphinx.ext.napoleon",
]
