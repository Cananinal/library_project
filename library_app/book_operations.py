from library_app.api_lookup import lookup_book


def _prompt_valid_year(default_year=None):
    """Prompt until the user enters a valid integer year."""
    while True:
        suffix = f" [{default_year}]" if default_year is not None else ""
        user_input = input(f"Year{suffix}: ").strip()
        if user_input == "" and default_year is not None:
            return default_year
        try:
            return int(user_input)
        except ValueError:
            print("Invalid year. Please enter a numeric year (e.g., 1965).")


def add_book(books, use_api=True):
    """Add a new book (optionally assisted by Open Library lookup) to books."""
    title = input("Title: ").strip()
    if not title:
        print("Title cannot be empty. Book not added.")
        return False

    author = None
    year = None

    if use_api:
        match = lookup_book(title)
        if match:
            print(f"Found online -> Author: {match['author']}, Year: {match['year']}")
            use_match = input("Use these details? (y/n): ").strip().lower()
            if use_match in ("y", "yes", ""):
                author = match["author"]
                year = match["year"]

    if author is None:
        author = input("Author: ").strip() or "Unknown Author"

    if year is None:
        year = _prompt_valid_year()
    else:
        year = _prompt_valid_year(default_year=year)

    genre = input("Genre: ").strip() or "General"

    new_book = {
        "title": title,
        "author": author,
        "year": year,
        "genre": genre,
    }
    books.append(new_book)
    return True


def view_books(books):
    """Print all books in a readable, aligned format."""
    if not books:
        print("\nYour library is currently empty.")
        return

    count_label = "1 book" if len(books) == 1 else f"{len(books)} books"
    print(f"\n--- Your Library ({count_label}) ---")
    print(f"{'Title':<28} {'Author':<22} {'Year':<6} {'Genre'}")
    print("-" * 74)
    for book in books:
        print(
            f"{str(book.get('title', '')):<28} "
            f"{str(book.get('author', '')):<22} "
            f"{str(book.get('year', '')):<6} "
            f"{str(book.get('genre', ''))}"
        )


def search_books(books):
    """Search books by title or author (case-insensitive)."""
    term = input("Enter title or author to search: ").strip().lower()
    if not term:
        print("Search term cannot be empty.")
        return

    matches = [
        book for book in books
        if term in str(book.get("title", "")).lower()
        or term in str(book.get("author", "")).lower()
    ]

    if not matches:
        print(f"No books found matching '{term}'.")
        return

    print(f"\n--- Search Results ({len(matches)}) ---")
    for book in matches:
        print(f"- {book.get('title')} by {book.get('author')} ({book.get('year')}) [{book.get('genre')}]")


def delete_book(books):
    """Delete a book by title if found."""
    target_title = input("Enter the title of the book to delete: ").strip().lower()
    if not target_title:
        print("Please enter a book title.")
        return False

    for index, book in enumerate(books):
        if str(book.get("title", "")).lower() == target_title:
            removed = books.pop(index)
            print(f"Removed '{removed.get('title')}' from your library.")
            return True

    print(f"No book titled '{target_title}' was found in your library.")
    return False