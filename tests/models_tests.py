import pytest

from catalogue.models import Book, Catalogue
from catalogue.errors import (
    IncorrectEntityError,
    DuplicatedIdError,
    NotFoundObjectError
)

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




def test_valid_book_creation(book):
    assert book.id == "123"
    assert book.title == "Idiot"

@pytest.fixture
def book():
    return Book(
        id="123",
        title="Idiot",
        year=-11
    )
def test_invalid_book_creation(book):
    assert book.id == "123"
    assert book.title == "Idiot"
    assert book.year == -11

    with pytest.raises(IncorrectEntityError):
        pass