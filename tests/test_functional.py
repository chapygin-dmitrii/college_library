
from college_library.application import request_book, return_book


# Проверка запроса книги

def test_request_book_available():
    assert request_book(5, 2) == {
        "success": True,
        "message": "Книга доступна"
    }


def test_request_book_last_copy():
    assert request_book(5, 4) == {
        "success": True,
        "message": "Книга доступна"
    }


def test_request_book_all_borrowed():
    assert request_book(5, 5) == {
        "success": False,
        "message": "Нет доступных экземпляров"
    }


def test_request_book_zero_copies():
    assert request_book(0, 0) == {
        "success": False,
        "message": "Нет доступных экземпляров"
    }


def test_request_book_invalid_borrowed():
    assert request_book(5, -1) == {
        "success": False,
        "message": "Нет доступных экземпляров"
    }


# Проверка возврата книги

def test_return_book_on_time():
    assert return_book(0) == {
        "success": True,
        "late_fee": 0
    }


def test_return_book_one_day_late():
    assert return_book(1) == {
        "success": True,
        "late_fee": 10
    }


def test_return_book_five_days_late():
    assert return_book(5) == {
        "success": True,
        "late_fee": 50
    }


def test_return_book_negative_days():
    assert return_book(-2) == {
        "success": True,
        "late_fee": 0
    }

