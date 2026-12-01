import argparse
import sys

from errors import(
    CatalogueErrors,
    CLIConfigError,
    DamagedFileError,
    DuplicatedIdError,
    IncorrectEntityError,
    NotFoundObjectError,
    UnsupportedFileFormatError
    )

from models import Book, Catalogue, CustomArgumentParser


def parser(argv=None):
    format = argparse.RawTextHelpFormatter
    parser = CustomArgumentParser(
        prog = "catalogue",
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
            ""
            ""
            ""
        ),
        formatter_class=format        
    )

    subparser = parser.add_subparsers(
        dest = "command",
        required = True,
        title="Set of commands",
        parser_class=CustomArgumentParser
    )

    adding = subparser.add_parser(
        "add",
        description="Adding a book in the catalogue",
        help="Function to add your book in the catalogue"
    )

    adding.add_argument(
        "id",
        help = "Book id"
    )

    adding.add_argument(
        "title",
        help="Book title"
    )

    adding.add_argument(
        "catergory",
        help="Book category"
    )

    adding.add_argument(
        "year",
        help="Book year"
    )

    adding.add_argument(
        "author",
        help="Book author"
    )

    adding.add_argument(
        "publisher",
        help="Book publisher-company"
    )

    finding_by_name = subparser.add_parser(
        "find_by_name"
    )

