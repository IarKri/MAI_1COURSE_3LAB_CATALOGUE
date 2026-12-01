import argparse
import copy


from dataclasses import dataclass
from errors import (
    CLIConfigError,
    DuplicatedIdError,
    IncorrectEntityError,
    NotFoundObjectError
    )



@dataclass
class Book():
    id: str
    title: str
    category: str
    year: int
    author: str
    publisher: str

    def __post_init__(self):
        if not isinstance(self.id, str) or not self.id.strip():
            raise IncorrectEntityError("Incorrect entity: incorrect id")
        if not isinstance(self.title, str) or not self.title.strip():
            raise IncorrectEntityError("Incorrect entity: incorrect title")
        if not isinstance(self.category, str) or not self.category.strip():
            raise IncorrectEntityError("Incorrect entity: incorrect category")
        if not isinstance(self.year, int) or self.year < 0 or self.year > 2026:
            raise IncorrectEntityError("Incorrect entity: incorrect date")
        if not isinstance(self.author, str) or not self.author.strip():
            raise IncorrectEntityError("Incorrect entity: incorrect author")
        if not isinstance(self.publisher, str) or not self.publisher.strip():
            raise IncorrectEntityError("Incorrect entity: incorrect publisher")


class Catalogue():
    def __init__(self):
        self.books={}

    def add(self, book):
        if book.book_id in self.books:
            raise DuplicatedIdError("Id of this book already exists in the catalogue")
        
        self.books[book.book_id] = book

    def get(self, book_id):
        copy = self.books.get(book_id)

        return copy

    def remove(self, book_id):
        if book_id not in self.books:
            raise NotFoundObjectError("Book with this id is not in the catalogue yet")
        
        del self.books[book_id]

    def find_by_name(self, title):
        return [
            book for book in self.books.values()
            if book.title.lower() == title.lower()
        ]

    def find_by_category(self, category):
        return [
            book for book in self.books.values()
            if book.category.lower() == category.lower()
        ]


class CustomArgumentParser(argparse.ArgumentParser):
    '''
    Класс кастомных ошибок для argparser
    '''

    def error(self, message):
        '''
        Замена ошибки argparse на кастомную ошибку

        Args:
            error: информация об ошибке argparse

        Raises:
            CLIConfigError: ошибка аргументов командной строки

        '''
        raise CLIConfigError(message)