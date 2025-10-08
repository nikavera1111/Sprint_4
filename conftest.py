import pytest
from main import BooksCollector
from data import *


@pytest.fixture(scope="function")
def collector():
    my_collector = BooksCollector()
    return my_collector

@pytest.fixture(scope="function")
def collector_book_exist():
    my_collector = BooksCollector()
    my_collector.books_genre = collector_book_exist_books_genre.copy()
    return my_collector

@pytest.fixture(scope="function")
def collector_book_favorites():
    my_collector = BooksCollector()
    my_collector.books_genre = collector_book_exist_books_genre.copy()
    my_collector.favorites = ['Книжка 2','Книжка 3', 'Книжка 4']
    return my_collector

