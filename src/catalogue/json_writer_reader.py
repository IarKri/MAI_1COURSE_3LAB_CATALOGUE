import json


from pathlib import Path


from .errors import CatalogueErrors, FormatError, IncorrectEntityError, JSONFileError
from .models import Book


def json_reader(file):
    '''
    '''
    path = Path(file)
    try:
        with open(path, 'r', encoding="utf-8") as json_file:
            data = json.load(json_file)

        if not isinstance(data, dict):
            raise JSONFileError("File is not JSON file")

        return data

    except json.JSONDecodeError as error:
        raise JSONFileError(f"{error}: File is not JSON file")

    except OSError as error:
        raise JSONFileError(f"Cannot read file {file}: {error}")

def catalogue_loader(catalogue, data):

    try:
        if data is not None:
            books = data["books"]
        else:
            raise JSONFileError("Incorrect JSON file")
    except KeyError as error:
        raise JSONFileError(f"{error}: JSON file contains an error")

    if not isinstance(data["books"], list):
        raise JSONFileError('"Books" must be a list')
    if "format_version" not in data:
        raise FormatError("File must contain format version")

    if  data["format_version"] != 1.0:
        raise FormatError("Format version of the file must be 1.0")

    for book_data in books:
        try:
            book = Book(
                id=book_data["id"],
                title=book_data["title"],
                category=book_data["category"],
                year=book_data["year"],
                author=book_data["author"],
                publisher=book_data["publisher"]
            )

            catalogue.add(book)

        except CatalogueErrors:
            raise
        except (KeyError, ValueError, TypeError) as error:
            raise IncorrectEntityError(f"Cannot add a book: {error}")

    return catalogue

def json_writer(file, catalogue):

    path=Path(file)

    data = {
        "format_version":1.0,
        "books": [
            {
                "id": book.id,
                "title": book.title,
                "category": book.category,
                "year": book.year,
                "author": book.author,
                "publisher": book.publisher
            }
            for book in catalogue
        ]
    }

    with open(path, "w", encoding="utf-8") as json_file:

        json.dump(
                data,
                json_file,
                ensure_ascii=False,
                indent=4
            )
