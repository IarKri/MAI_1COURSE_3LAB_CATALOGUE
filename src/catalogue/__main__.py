import argparse
import sys

from .errors import (
    CatalogueErrors,
    FormatError,
    IncorrectEntityError,
    UnsupportedFileFormatError
)

from .json_writer_reader import json_reader, json_writer, catalogue_loader
from .models import Book, Catalogue, CustomArgumentParser


def parser(argv=None):
    '''
    Формирует парсер аргументов

    Args:
        Argv: Аргументы, подающиеся на вход

    Returns:
        argparse.Namespace: объект с указанными полями 
    '''
    format = argparse.RawTextHelpFormatter
    parser = CustomArgumentParser(
        prog="catalogue",
        description=(
            "Books catalogue\n"
            "Supports:\n"
            "   Adding items in the catalogue\n"
            "   Getting items from the catalogue\n"
            "   Finding items by category\n"
            "   Finding items by name\n"
            "   Getting length of the catalogue\n"
            "   Printing all information about books from the catalogue\n"
            "   Check if the book is in the catalogue"
        ),
        epilog=(
            "Examples:\n"
            "python -m catalogue add\n"
            "python -m catalogue get\n"
            "python -m catalogue remove\n"
            "python -m catalogue find_by_category\n"
            "python -m catalogue find_by_name\n"
            "python -m catalogue length\n"
            "python -m catalogue list\n"
            "python -m catalogue contains\n"
            "python -m catalogue import books.json\n"
            "python -m catalogue --export books.json\n"
            "python -m cayalogue --export storage/export.json import storage/import.json\n"
        ),
        formatter_class=format
    )

    subparser = parser.add_subparsers(
        dest="command",
        required=True,
        title="Set of commands",
        parser_class=CustomArgumentParser
    )

    adding = subparser.add_parser(
        "add",
        description="Adding a book in the catalogue",
        help="Function to add your book in the catalogue"
    )

    finding_by_name = subparser.add_parser(
        "find_by_name",
        help="Command to find a book by its title"
    )

    finding_by_name.add_argument(
        "book_title",
        help="Title of the book to find"
    )

    finding_by_category = subparser.add_parser(
        "find_by_category",
        help="Command to find books by category"
    )

    finding_by_category.add_argument(
        "book_category",
        help="Category to find books into"
    )

    getting = subparser.add_parser(
        "get",
        help="Command to get the book from the catalogue by ID"
    )

    getting.add_argument(
        "book_id",
        help="Book to get from the catalogue"
    )

    removing = subparser.add_parser(
        "remove",
        help="Command to remove the book from the catalogue by its ID"
    )

    removing.add_argument(
        "book_id",
        help="Book to remove from the catalogue"
    )

    length = subparser.add_parser(
        "length",
        help="Command to return the number of the books in the catalogue"
    )

    iteration = subparser.add_parser(
        "list",
        help="Command to return all the books from the catalogue"
    )

    content = subparser.add_parser(
        "contains",
        help="Command to check existence of the book in the catalogue"
    )

    content.add_argument(
        "content",
        help="Checking if book with current id exists if the catalogue"
    )

    parser.add_argument(
        "--export",
        default="storage/export.json",
        help="Path to the catalogue file to download into"
    )

    imported = subparser.add_parser(
        "import",
        help="Command to import catalogue"
    )

    imported.add_argument(
        "file",
        help="Path to the catalogue file to download from"
    )

    read_view = subparser.add_parser(
        "read-only-view",
        help="Command to return the catalogue in a format of the read-only-view"

    )

    return parser.parse_args(argv)


def main(argv=None):
    """
    Запускает работу всей программы

    Args:
        argv: Аргументы, подающиеся на вход

    Raises:
        UnsupportedFileFormatError: формат файла не json

        FormatError: ошибка формата версии

        IncorrectEntityError: некорректная сущность
    """
    args = parser(argv)

    data = None

    try:
        data = json_reader(args.export)
        catalogue = catalogue_loader(Catalogue(), data)
    except FileNotFoundError:
        pass

    if args.command == "import":

        if not args.file.endswith(".json"):
            raise UnsupportedFileFormatError(
                f"Unsupported file format: {args.file}")
        try:
            exported_catalogue = catalogue_loader(Catalogue(), data)
        except FormatError as error:
            raise FormatError(f"Export file: {error}")

        data = json_reader(args.file)

        try:
            imported_catalogue = catalogue_loader(Catalogue(), data)
        except FormatError as error:
            raise FormatError(f"Import file: {error}")

        temp_catalogue = Catalogue()
        for book in exported_catalogue:
            temp_catalogue.add(book)
        for book in imported_catalogue:
            temp_catalogue.add(book)
        json_writer(args.export, temp_catalogue)
        print("Your catalogue was successfully imported")

    elif args.command == "add":

        print("\nEnter the id of your book: ")
        book_id = input()

        print("\nEnter the title of your book: ")
        title = input()

        print("\nEnter the category of your book: ")
        category = input()

        print("\nEnter the year of your book: ")
        try:
            year = int(input())
        except ValueError:
            raise IncorrectEntityError("Incorrect year")

        print("\nEnter the author of your book: ")
        author = input()

        print("\nEnter the publisher of your book: ")
        publisher = input()

        book = Book(
            id=book_id,
            title=title,
            category=category,
            year=year,
            author=author,
            publisher=publisher
        )
        catalogue.add(book)
        json_writer(args.export, catalogue)
        print("\nYour book was successfully added into the catalogue")

    elif args.command == "get":
        print(catalogue.get(args.book_id))

    elif args.command == "remove":
        catalogue.remove(args.book_id)
        json_writer(args.export, catalogue)
        print(
            f"Book with id {args.book_id} was successefully removed from the catalogue")

    elif args.command == "find_by_name":
        print(catalogue.find_by_name(args.book_title))

    elif args.command == "find_by_category":
        print(catalogue.find_by_category(args.book_category))

    elif args.command == "length":
        print(len(catalogue))

    elif args.command == "list":
        for book in catalogue:
            print(book)

    elif args.command == "contains":
        print(args.content in catalogue)

    elif args.command == "read-only-view":
        print(catalogue.read_only_view())


if __name__ == "__main__":
    try:
        main()

    except CatalogueErrors as error:
        print(f"{error}")
        sys.exit(2)
