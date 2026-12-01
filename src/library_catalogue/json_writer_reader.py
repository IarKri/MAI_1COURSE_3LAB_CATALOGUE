import json


from errors import IncorrectEntityError, JSONFileError
from models import Book
from pathlib import Path




def json_reader(file):
    '''
    '''
    path = Path(file)
    try:
        with open(path, 'r', encoding="utf-8") as file:
            data = json.loads(file)

        return data

    except json.JSONDecodeError as error:
        raise JSONFileError(f"{error}: File {file} is not JSON file")


def json_writer(file, data):

    if data is not None:
        books = data["books"]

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

        except ValueError as error:
            raise IncorrectEntityError(f"Incorrect entity of the book: {error}")

        except KeyError as error:
            raise IncorrectEntityError(f"Incorrect entity of the book: {error}")
        
    with open(file, "w", encoding="utf-8") as file:
        

    
    