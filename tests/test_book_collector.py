import pytest


class TestBooksCollector:

    @pytest.mark.parametrize("length", [1, 40])
    def test_add_new_book(self, collector, length):
        title = "А" * length
        collector.add_new_book(title)
        assert collector.get_book_genre(title) == ""

    @pytest.mark.parametrize("title", ["", "А" * 41])
    def test_add_new_book_invalid_length(self, collector, title):
        before = collector.get_books_genre().copy()
        collector.add_new_book(title)
        assert collector.get_books_genre() == before

    def test_set_book_genre_invalid_book(self, collector):
        collector.set_book_genre("Нет в коллекции", "Ужасы")
        assert "Нет в коллекции" not in collector.get_books_genre()

    def test_set_book_genre_invalid_genre(self, collector):
        title = "Гордость и предубеждение и зомби"
        collector.set_book_genre(title, "Ужасы")
        collector.set_book_genre(title, "Поэзия")
        assert collector.get_book_genre(title) == "Ужасы"

    @pytest.mark.parametrize(
        'genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии']
    )
    # проверка установки жанра для книги
    def test_set_book_genre(self, collector, genre):
        collector.set_book_genre('Гордость и предубеждение и зомби', genre)
        assert collector.books_genre['Гордость и предубеждение и зомби'] == genre

    @pytest.mark.parametrize(
        'genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии']
    )
    # получение жанра книги по ее имени
    def test_get_book_genre_name(self, collector, genre):
        collector.add_new_book('Тестовая книга')
        collector.set_book_genre('Тестовая книга', genre)
        assert collector.get_book_genre('Тестовая книга') == genre

    @pytest.mark.parametrize(
        'genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии']
    )
    # вывод списка книг с определенным жанром
    def test_get_books_with_specific_genre(self, collector, genre):
        collector.set_book_genre('Гордость и предубеждение и зомби', genre)
        assert collector.get_books_with_specific_genre(genre) == ['Гордость и предубеждение и зомби']

    @pytest.mark.parametrize(
        'genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии']
    )
    # получение словаря books_genre
    def test_get_books_genre_dict(self, collector, genre):
        collector.set_book_genre('Гордость и предубеждение и зомби', genre)
        collector.set_book_genre('Что делать, если ваш кот хочет вас убить', genre)
        expected_result = {
            'Гордость и предубеждение и зомби': genre,
            'Что делать, если ваш кот хочет вас убить': genre
        }
        assert collector.get_books_genre() == expected_result

    @pytest.mark.parametrize("genre", ["Фантастика", "Мультфильмы", "Комедии"])
    def test_books_for_children(self, collector, genre):
        collector.add_new_book("Для детей")
        collector.set_book_genre("Для детей", genre)
        collector.set_book_genre("Гордость и предубеждение и зомби", "Ужасы")
        collector.set_book_genre("Что делать, если ваш кот хочет вас убить", "Детективы")
        collector.add_new_book("Без жанра")
        assert collector.get_books_for_children() == ["Для детей"]

    # добавление книг в избранное
    def test_add_book_in_favorites(self, collector):
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Что делать, если ваш кот хочет вас убить')
        assert collector.favorites == ['Гордость и предубеждение и зомби', 'Что делать, если ваш кот хочет вас убить']

    # добавление отсутствующей книги в избранное
    def test_add_book_in_favorites_not_name_book(self, collector):
        collector.add_book_in_favorites('Тестовая книга')
        assert collector.favorites == []

    # удаление книги из избранного
    def test_delete_book_from_favorites_true(self, collector):
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Что делать, если ваш кот хочет вас убить')
        collector.delete_book_from_favorites('Гордость и предубеждение и зомби')
        assert collector.favorites == ['Что делать, если ваш кот хочет вас убить']

    # удаление отсутствующей книги из избранного
    def test_delete_book_from_favorites_false(self, collector):
        collector.delete_book_from_favorites('Гордость и предубеждение и зомби')
        assert collector.favorites == []

    # получение списка избранных книг
    def test_get_list_of_favorites_books(self, collector):
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        collector.add_book_in_favorites('Что делать, если ваш кот хочет вас убить')
        expected_result = [
            'Гордость и предубеждение и зомби',
            'Что делать, если ваш кот хочет вас убить'
        ]
        assert collector.get_list_of_favorites_books() == expected_result
