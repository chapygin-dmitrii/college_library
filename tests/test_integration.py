
from college_library.application import request_book, return_book


# Интеграционные тесты выдачи книг

def test_integration_book_available():
    result = request_book(5, 3)

    assert result["success"] is True
    assert result["message"] == "Книга доступна"


def test_integration_all_books_borrowed():
    result = request_book(5, 5)

    assert result["success"] is False
    assert result["message"] == "Нет доступных экземпляров"


def test_integration_zero_copies():
    result = request_book(0, 0)

    assert result["success"] is False


def test_integration_borrowed_more_than_total():
    result = request_book(5, 6)

    assert result["success"] is False


def test_integration_negative_borrowed():
    result = request_book(5, -1)

    assert result["success"] is False



def test_integration_return_on_time():
    result = return_book(0)

    assert result["success"] is True
    assert result["late_fee"] == 0


def test_integration_return_one_day_late():
    result = return_book(1)

    assert result["success"] is True
    assert result["late_fee"] == 10


def test_integration_return_five_days_late():
    result = return_book(5)

    assert result["success"] is True
    assert result["late_fee"] == 50


def test_integration_return_negative_days():
    result = return_book(-2)

    assert result["success"] is True
    assert result["late_fee"] == 0
