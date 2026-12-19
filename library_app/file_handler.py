import csv
import json
import os


def load_library(filepath):
    """Load books from a JSON file safely, returning a list of book dicts."""
    if not os.path.exists(filepath):
        return []

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
        if isinstance(data, list):
            return data
        print("Warning: Library file format was unexpected. Starting with an empty library.")
        return []
    except json.JSONDecodeError:
        print(f"Warning: '{filepath}' contains broken JSON. Starting with an empty library.")
        return []
    except OSError as exc:
        print(f"Error reading '{filepath}': {exc}")
        return []


def save_library(filepath, books):
    """Save the list of books to a human-readable JSON file."""
    parent_dir = os.path.dirname(filepath)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    try:
        with open(filepath, "w", encoding="utf-8") as file:
            json.dump(books, file, indent=4, ensure_ascii=False)
    except OSError as exc:
        print(f"Error saving library to '{filepath}': {exc}")


def export_to_csv(books, filepath):
    """Export books list to a CSV file with header: title,author,year,genre."""
    parent_dir = os.path.dirname(filepath)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    fieldnames = ["title", "author", "year", "genre"]
    try:
        with open(filepath, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for book in books:
                writer.writerow({
                    "title": book.get("title", ""),
                    "author": book.get("author", ""),
                    "year": book.get("year", ""),
                    "genre": book.get("genre", ""),
                })
        print(f"Library exported successfully to '{filepath}'.")
    except OSError as exc:
        print(f"Error exporting to CSV '{filepath}': {exc}")


def import_from_csv(filepath):
    """Import books from a CSV file and return a list of book dictionaries."""
    imported_books = []
    try:
        with open(filepath, "r", newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                title = (row.get("title") or "").strip()
                author = (row.get("author") or "").strip()
                raw_year = (row.get("year") or "").strip()
                genre = (row.get("genre") or "").strip()

                if not title or not author:
                    continue

                try:
                    year = int(raw_year)
                except ValueError:
                    year = 0

                imported_books.append({
                    "title": title,
                    "author": author,
                    "year": year,
                    "genre": genre or "Unknown",
                })
        return imported_books
    except FileNotFoundError:
        print(f"Error: CSV file '{filepath}' was not found.")
        return []
    except OSError as exc:
        print(f"Error reading CSV file '{filepath}': {exc}")
        return []