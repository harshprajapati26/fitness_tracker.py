"""
file_handler.py
---------------
Handles all file and path related work using Python's built-in `os` module.
"""

import os

DEFAULT_CSV_NAME = "fitness_activities.csv"


def get_csv_path(filename=DEFAULT_CSV_NAME):
    """Return the full path of the CSV file.

    The file is always looked up next to the script, so the program
    works no matter which folder it is started from.
    """
    base_folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_folder, filename)


def file_exists(path):
    """Return True if the given file exists."""
    return os.path.isfile(path)


def is_file_empty(path):
    """Return True if the file exists but has no content at all."""
    return os.path.isfile(path) and os.path.getsize(path) == 0
