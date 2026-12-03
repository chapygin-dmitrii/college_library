from PySide6.QtCore import QObject, Signal


def calculate_late_fee(days_overdue: int) -> int:
    if days_overdue <= 0:
        return 0
    return days_overdue * 10


class BookIssueService(QObject):
    result_ready = Signal(str)

    def issue_book(self, name: str, book: str, period: str):
        message = (
            f"Книга «{book}» выдана читателю "
            f"{name} на {period}"
        )
        self.result_ready.emit(message)
