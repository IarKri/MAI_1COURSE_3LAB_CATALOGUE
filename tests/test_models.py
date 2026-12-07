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


@pytest.fixture
def catalogue():
    return Catalogue()


def test_valid_book_creation(book):
    assert book.id == "123"
    assert book.title == "Idiot"


def test_invalid_book_creation():
    with pytest.raises(IncorrectEntityError):
        return Book(
            id="123",
            title="Idiot",
            category="Novel",
            year=-11,
            author="Dostoevskiy",
            publisher="Prosvyaschenie"
        )


def test_add_book(catalogue, book):
    catalogue.add(book)

    assert len(catalogue) == 1
    assert book.id in catalogue


def test_get_book(catalogue, book):
    catalogue.add(book)

    get_book = catalogue.get(book.id)

    assert get_book == book


def test_remove_book(catalogue, book):
    catalogue.add(book)

    catalogue.remove(book.id)

    assert len(catalogue) == 0


def test_duplicated_id(catalogue, book):
    catalogue.add(book)

    book_2 = book
    with pytest.raises(DuplicatedIdError):
        assert catalogue.add(book_2)


def test_find_by_name(catalogue, book):
    catalogue.add(book)

    assert catalogue.find_by_name("Idiot") == [book]


def test_find_by_category(catalogue, book):
    catalogue.add(book)

    assert catalogue.find_by_category("Novel") == [book]


def test_iteration_order(catalogue):
    books = [
        Book("1", "A", "Cat", 2020, "Author", "Pub"),
        Book("2", "B", "Cat", 2021, "Author", "Pub"),
        Book("3", "C", "Cat", 2022, "Author", "Pub")
    ]

    for book in books:
        catalogue.add(book)

    assert list(catalogue) == books


def test_remove_not_existing_id(catalogue):
    with pytest.raises(NotFoundObjectError):
        catalogue.remove("1")


def test_getting_not_existing_book(catalogue):
    with pytest.raises(NotFoundObjectError):
        assert catalogue.get("1")


def test_find_by_name_not_existing_book(catalogue):
    with pytest.raises(NotFoundObjectError):
        assert catalogue.find_by_name("1")


def test_find_by_category_not_existing_book(catalogue):
    with pytest.raises(NotFoundObjectError):
        assert catalogue.find_by_name("1")


def test_len_catalogue(catalogue, book):
    catalogue.add(book)

    assert len(catalogue) == 1


def test_iteration_catalogue(catalogue, book):
    catalogue.add(book)

    assert list(catalogue) == [Book(id='123', title='Idiot', category='Novel',
                                    year=1800, author='Dostoevskiy', publisher='Prosvyaschenie')]


def test_contain_book_in_catalogue(catalogue, book):
    catalogue.add(book)

    assert book.id in catalogue
