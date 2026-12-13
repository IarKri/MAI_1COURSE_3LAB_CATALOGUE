from pathlib import Path


import pytest


from catalogue.models import Book, Catalogue
from catalogue.errors import (
    FormatError,
    IncorrectEntityError,
    JSONFileError,
)
from catalogue.json_writer_reader import catalogue_loader, json_reader, json_writer


@pytest.fixture
def book():
    return Book(
        id="123",
        title="Idiot",
        category="Novel",
        year=1800,
        author="Dostoevskiy",
        publisher="Prosvyaschenie"
    )


def test_json_file_with_error(tmp_path):
    file = Path(tmp_path/"test_error_file.json")

    file.write_text("{error}", encoding="utf-8")

    with pytest.raises(JSONFileError):
        assert json_reader(file)


def test_unknown_version_format_error():
    data = {"format_version": 3.0,
            "books": []
            }
    with pytest.raises(FormatError):
        catalogue_loader(Catalogue(), data)


def test_no_version_format_error():
    data = {
        "books": []
    }
    with pytest.raises(FormatError):
        catalogue_loader(Catalogue(), data)


def test_round_trip_json(tmp_path, book):
    file = tmp_path/"test_roud_trip_json_file.json"
    catalogue = Catalogue()

    catalogue.add(book)
    json_writer(file, catalogue)

    data = json_reader(file)

    catalogue = catalogue_loader(Catalogue(), data)

    assert len(catalogue) == 1
    assert catalogue.get("123") == book


def test_absence_of_partial_changes(book):

    first_book = book
    catalogue = Catalogue()
    catalogue.add(first_book)
    correct_catalogue = list(catalogue)

    data = {
        "format_version": 1.1,
        "books": [
            {
                "id": "123",
                "title": "title",
                "category": "fantasy",
                "year": 2020,
                "author": "Author",
                "publisher": "Publisher"
            },
            {
                "id": "321",
                "title": "title title",
                "category": "fantasy",
                "year": -100,
                "author": "auth",
                "publisher": "pub"
            }
        ]
    }

    with pytest.raises(IncorrectEntityError):
        catalogue_loader(catalogue, data)

    assert list(catalogue) == correct_catalogue
