class CatalogueErrors(Exception):
    '''
    Родительский класс ошибок
    '''
    pass


class IncorrectEntityError(CatalogueErrors):
    '''
    Класс ошибки неверной сущности

    Наследуется от CatalogueErrors
    '''
    pass


class DuplicatedIdError(CatalogueErrors):
    '''
    Класс ошибки дуюликации ID

    Наследуется от CatalogueErrors
    '''
    pass


class NotFoundObjectError(CatalogueErrors):
    '''
    Класс ошибки ненайденного объекта

    Наследуется от CatalogueErrors
    '''
    pass


class FormatError(CatalogueErrors):
    '''
    Класс ошибки формата версии файла

    Наследуется от CatalogueErrors
    '''
    pass


class CLIConfigError(CatalogueErrors):
    '''
    Класс ошибки аргументов командной строки

    Наследуется от CatalogueErrors
    '''
    pass


class JSONFileError(CatalogueErrors):
    '''
    Класс ошибки в json файле

    Наследуется от CatalogueErrors
    '''
    pass


class UnsupportedFileFormatError(CatalogueErrors):
    '''
    Класс ошибки анализа неподдерживаемого формата файла

    Наследуется от CatalogueErrors
    '''
    pass
