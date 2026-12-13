import argparse
import copy
from types import MappingProxyType


from dataclasses import dataclass
from .errors import (
    CLIConfigError,
    DuplicatedIdError,
    IncorrectEntityError,
    NotFoundObjectError
)


@dataclass(frozen=True)
class Book():
    '''
    Класс книга

    Хранит в себе информацию о книге

    Attributes:
        id: идентификатор книги

        title: название книги

        category: категория книги

        year: год написания книги

        author: автор книги

        publisher: издательство книги
    '''
    id: str
    title: str
    category: str
    year: int
    author: str
    publisher: str

    def __post_init__(self):
        '''
        Проверка атрибутов книги

        Raises:
            IncorrectEntityError: некорректная сущность
        '''
        if not isinstance(self.id, str) or not self.id.strip():
            raise IncorrectEntityError("\nIncorrect entity: incorrect id")
        if not isinstance(self.title, str) or not self.title.strip():
            raise IncorrectEntityError("\nIncorrect entity: incorrect title")
        if not isinstance(self.category, str) or not self.category.strip():
            raise IncorrectEntityError(
                "\nIncorrect entity: incorrect category")
        if type(self.year) is not int or self.year < 0 or self.year > 2026:
            raise IncorrectEntityError("\nIncorrect entity: incorrect date")
        if not isinstance(self.author, str) or not self.author.strip():
            raise IncorrectEntityError("\nIncorrect entity: incorrect author")
        if not isinstance(self.publisher, str) or not self.publisher.strip():
            raise IncorrectEntityError(
                "\nIncorrect entity: incorrect publisher")


class Catalogue():
    '''
    Класс каталог

    Хранит в себе книги

    Attributes:
        books: книги
    '''

    def __init__(self):
        '''
        Инициализация атрибутов
        '''
        self.books = {}

    def add(self, book):
        '''
        Метод добавления книги в каталог

        Args:
            book: книга

        Raises:
            DuplicatedIdError: ID книги, добавляемой в каталог, уже хранистя в каталоге

        '''
        if book.id in self.books:
            raise DuplicatedIdError(
                "\nBook with this ID already exists in the catalogue")

        self.books[book.id] = book

    def get(self, book_id):
        '''
        Метод получения книги из каталога

        Args:
            book_id: идентификатор книги

        Returns: книга с заданным идентификатором
        '''
        if book_id not in self.books:
            raise NotFoundObjectError(
                "\nBook with this id is not in the catalogue yet")
        return copy.deepcopy(self.books.get(book_id))

    def remove(self, book_id):
        '''
        Метод удаления книги из каталога

        Args:
            book_id: идентификатор книги

        Raises:
            NotFoundObjectError: Объект не был найден в каталоге
        '''
        if book_id not in self.books:
            raise NotFoundObjectError(
                "\nBook with this id is not in the catalogue yet")

        del self.books[book_id]

    def find_by_name(self, title):
        '''
        Метод поиска объекта в каталоге по названию

        Args:
            title: название книги

        Raises:
            NotFoundObjectError: Объект не был найден в каталоге

        Returns: книга с заданным названием
        '''
        if not any(book.title.lower() == title.lower() for book in self.books.values()):
            raise NotFoundObjectError(
                "\nBook with this title is not in the catalogue yet")

        return [copy.deepcopy(book) for book in self.books.values() if
                book.title.lower() == title.lower()]

    def find_by_category(self, category):
        '''
        Метод поиска объекта в каталоге по категории

        Args:
            category: категория книги

        Raises:
            NotFoundObjectError: Объект не был найден в каталоге

        Returns: книга с заданной категорией
        '''
        if not any(book.category.lower() == category.lower() for book in self.books.values()):
            raise NotFoundObjectError(
                "\nBooks of this category are not in the catalogue yet")

        return [copy.deepcopy(book) for book in self.books.values() if
                book.category.lower() == category.lower()]

    def __len__(self):
        '''
        Метод подсчета длины каталога

        Returns: длина каталога
        '''
        return len(self.books)

    def __iter__(self):
        '''
        Метод получения содержимого каталога

        Возвращает копии книг в порядке их добавления в каталог

        Returns: все книги каталога
        '''
        return iter(copy.deepcopy(list(self.books.values())))

    def __contains__(self, book_id):
        return book_id in self.books

    def read_only_view(self):
        return MappingProxyType(self.books)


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
