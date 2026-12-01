import argparse


from dataclasses import dataclass
from models import (
    CLIConfigError,
    IncorrectEntityError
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
    pass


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