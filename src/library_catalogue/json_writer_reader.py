import json


from errors import CatalogueErrors, IncorrectEntityError, JSONFileError
from models import Book, Catalogue
from pathlib import Path


def json_reader(file):
    '''
    '''
    path = Path(file)
    try:
        with open(path, 'r', encoding="utf-8") as file:
            data = json.load(file)

        return data

    except json.JSONDecodeError as error:
        raise JSONFileError(f"{error}: File {file} is not JSON file")

    except OSError as error:
        raise JSONFileError(f"Cannot read file {file}: {error}")

def catalogue_loader(data):

    if data is not None:
        books = data["books"]

    else:
        raise JSONFileError("Incorrect JSON file")

    catalogue = Catalogue()

    for book in books:

        try:
            book = Book(
            id=book["id"],
            title=book["title"],
            category=book["category"],
            year=book["year"],
            author=book["author"],
            publisher=book["publisher"]
            )

            catalogue.add(book)

        except (CatalogueErrors, KeyError, ValueError, TypeError) as error:
            raise IncorrectEntityError(f"Cannot add a book{error}")

    return catalogue

def json_writer(file, catalogue):
    data = {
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
    
    with open(file, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=4
            )