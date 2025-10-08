
from main import BooksCollector
from data import *
import pytest


class TestBooksCollector:

    @pytest.mark.parametrize(
            'book_name, len_dict',
            [
                [['книга1'], 1],
                [['книга1', 'книга2'], 2],
                [['книга1', 'книга1'], 1],
                [['Добавили одну книгу, но в названии очень много символов'], 0],
                [[''], 0]
            ])
    def test_add_new_book(self, book_name, len_dict, collector):
        for i in book_name:
            collector.add_new_book(i)
        assert len(collector.get_books_genre()) == len_dict

    def test_add_new_book_without_genre(self, collector):
        name = 'Книга'
        collector.add_new_book(name)
        assert collector.get_book_genre(name) == ''


    @pytest.mark.parametrize(
            'name, genre, check_genre',
            [
                ['Книжка','Фантастика','Фантастика'],
                ['Книжка','Такого жанра нет', ''],
                ['Книжка другая','Фантастика', None],
                ['Книжка другая','Такого жанра нет', None],
                ['Книжка','', ''],
                ['Книжка', None , ''],
                ['','Фантастика', None]
            ])
    def test_set_book_genre(self, name, genre, check_genre, collector_book_exist): 
        collector_book_exist.set_book_genre(name, genre)
        assert collector_book_exist.get_book_genre(name) == check_genre

    @pytest.mark.parametrize(
            'genre, names_list',
            [
                ['Фантастика', ['Книжка 1', 'Книжка 2']],
                ['Комедии', []],
                ['Дорамы', []]
            ]
    )
    def test_get_books_with_specific_genre(self, genre, names_list, collector_book_exist):
        assert collector_book_exist.get_books_with_specific_genre(genre) == names_list

    def test_get_books_genre(self, collector_book_exist):
        assert collector_book_exist.get_books_genre() == collector_book_exist_books_genre

    @pytest.mark.parametrize(
        'books_dict, kids_books',
        [
            [books_dict1, kids_books1],
            [books_dict2, kids_books2]
        ])
    def test_get_books_for_children(self, books_dict, kids_books, collector):
        for k,v in books_dict.items():
            collector.add_new_book(k)
            collector.set_book_genre(k,v)
        assert sorted(collector.get_books_for_children()) == sorted(kids_books)

    @pytest.mark.parametrize(
            'book_name, count_books',
            [
                [['Книжка 1'], 1],
                [['Книжка 1', 'Книжка 2'], 2],
                [['Книжка 1', 'Книжка 1'], 1],
                [['Книжка 8'], 0]
            ])
    def test_add_book_in_favorites(self, book_name, count_books, collector_book_exist):
        for i in book_name:
            collector_book_exist.add_book_in_favorites(i)
        assert len(collector_book_exist.get_list_of_favorites_books()) == count_books

    @pytest.mark.parametrize(
            'book_name, count_books',
            [
                [['Книжка 2'], 2],
                [['Книжка 2', 'Книжка 3'], 1],
                [['Книжка 2', 'Книжка 2'], 2],
                [['Книжка 8'], 3]
            ])
    def test_delete_book_from_favorites(self, book_name, count_books, collector_book_favorites):
        for i in book_name:
            collector_book_favorites.delete_book_from_favorites(i)
        assert len(collector_book_favorites.get_list_of_favorites_books()) == count_books

    
    def test_get_list_of_favorites_books(self, collector_book_favorites):
        assert collector_book_favorites.get_list_of_favorites_books() == check_favorites
    
