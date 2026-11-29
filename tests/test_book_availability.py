from college_library.book_availability import is_book_available


def test_book_available():
    assert is_book_available(5, 2) is True


def test_book_available_with_four_borrowed():
    assert is_book_available(5, 4) is True


def test_all_books_borrowed():
    assert is_book_available(5, 5) is False


def test_zero_total_copies():
    assert is_book_available(0, 0) is False


def test_negative_borrowed_copies():
    assert is_book_available(5, -1) is False


def test_borrowed_more_than_total():
    assert is_book_available(5, 6) is False
