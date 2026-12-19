import os
from library_app.book_operations import (
    add_book,
    delete_book,
    search_books,
    view_books,
)
from library_app.file_handler import (
    export_to_csv,
    import_from_csv,
    load_library,
    save_library,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LIBRARY_FILE = os.path.join(BASE_DIR, "data", "library.json")
DEFAULT_CSV_FILE = os.path.join(BASE_DIR, "data", "library_export.csv")


def main_menu():
    """Display menu options and return the user's choice."""
    print("\n===== Personal Library Manager =====")
    print("1. Add a book")
    print("2. View all books")
    print("3. Search books")
    print("4. Delete a book")
    print("5. Export to CSV")
    print("6. Import from CSV")
    print("7. Exit")
    return input("Choose an option: ").strip()


def main():
    """Run the Personal Library Manager application."""
    books = load_library(LIBRARY_FILE)
    if not os.path.exists(LIBRARY_FILE):
        save_library(LIBRARY_FILE, books)

    while True:
        choice = main_menu()

        if choice == "1":
            if add_book(books, use_api=True):
                save_library(LIBRARY_FILE, books)
                print("Book added and saved!")
        elif choice == "2":
            view_books(books)
        elif choice == "3":
            search_books(books)
        elif choice == "4":
            if delete_book(books):
                save_library(LIBRARY_FILE, books)
        elif choice == "5":
            csv_path = input(f"CSV export path [{DEFAULT_CSV_FILE}]: ").strip() or DEFAULT_CSV_FILE
            export_to_csv(books, csv_path)
        elif choice == "6":
            csv_path = input(f"CSV import path [{DEFAULT_CSV_FILE}]: ").strip() or DEFAULT_CSV_FILE
            imported = import_from_csv(csv_path)
            if imported:
                books.extend(imported)
                save_library(LIBRARY_FILE, books)
                print(f"Imported {len(imported)} book(s) and saved!")
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()