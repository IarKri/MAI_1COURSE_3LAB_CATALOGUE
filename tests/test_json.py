import pytest


from pathlib import Path


from catalogue.models import Book, Catalogue
from catalogue.errors import (
    DuplicatedIdError,
    FormatError,
    IncorrectEntityError,
    JSONFileError,
    NotFoundObjectError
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
    data = {"format_version":3.0,
            "books":[]
            }
    with pytest.raises(FormatError):
        catalogue_loader(Catalogue(), data)

def test_no_version_format_error():
    data = {
            "books":[]
            }
    with pytest.raises(FormatError):
        catalogue_loader(Catalogue(), data)

def test_round_trip_json(tmp_path, book):
    file = tmp_path/"test_roud_trip_json_file.json"
    catalogue = Catalogue()

    catalogue.add(book)
    json_writer(file, catalogue)

    data = json_reader(file)

    catalogue=catalogue_loader(Catalogue(), data)

    assert len(catalogue) == 1
    assert catalogue.get("123") == book

def test_absence_of_partial_changes():

    data = {
        "format_version": 1.0,
        "books": [
            {
                "id": "book1",
                "title": "Book 1",
                "category": "Fantasy",
                "year": 2020,
                "author": "Author 1",
                "publisher": "Publisher 1"
            },
            {
                "id": "book2",
                "title": "Book 2",
                "category": "Fantasy",
                "year": -100,
                "author": "Author 2",
                "publisher": "Publisher 2"
            }
        ]
    }


    with pytest.raises(IncorrectEntityError):
        assert catalogue_loader(Catalogue(), data)

    