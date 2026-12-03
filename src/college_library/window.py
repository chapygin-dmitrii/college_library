
from PySide6.QtWidgets import QMainWindow, QMessageBox

from college_library.ui_main_window import Ui_MainWindow
from .service import BookIssueService


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.service = BookIssueService()

        self.ui.pushButton_issue.clicked.connect(
            self.issue_book
        )

        self.service.result_ready.connect(
            self.show_result
        )

    def issue_book(self):
        name = self.ui.lineEdit_name.text().strip()
        book = self.ui.lineEdit_book.text().strip()
        period = self.ui.comboBox_period.currentText()

        if not name:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите имя читателя!"
            )
            return

        if not book:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите название книги!"
            )
            return

        self.service.issue_book(name, book, period)

    def show_result(self, message):
        self.ui.label_result.setText(message)

        QMessageBox.information(
            self,
            "Книга выдана",
            message
        )
