
from college_library.book_availability import is_book_available
from college_library.fees import calculate_late_fee


def request_book(total_copies, borrowed_copies):
    if is_book_available(total_copies, borrowed_copies):
        return {
            "success": True,
            "message": "Книга доступна"
        }

    return {
        "success": False,
        "message": "Нет доступных экземпляров"
    }


def return_book(days_overdue):
    late_fee = calculate_late_fee(days_overdue)

    return {
        "success": True,
        "late_fee": late_fee
    }
