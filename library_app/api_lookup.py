import requests


def lookup_book(title, timeout=5):
    """Search Open Library for a title and return {'author': ..., 'year': ...} or None."""
    try:
        response = requests.get(
            "https://openlibrary.org/search.json",
            params={"title": title, "limit": 1},
            timeout=timeout,
        )
        response.raise_for_status()
        data = response.json()

        docs = data.get("docs", [])
        if not docs:
            return None

        first_doc = docs[0]
        authors = first_doc.get("author_name")
        first_publish_year = first_doc.get("first_publish_year")

        if not authors or not isinstance(first_publish_year, int):
            return None

        return {
            "author": authors[0],
            "year": first_publish_year,
        }
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return None