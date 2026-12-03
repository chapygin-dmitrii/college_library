# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QLabel, QLineEdit,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(500, 400)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_title = QLabel(self.centralwidget)
        self.label_title.setObjectName(u"label_title")

        self.verticalLayout.addWidget(self.label_title)

        self.label_name = QLabel(self.centralwidget)
        self.label_name.setObjectName(u"label_name")

        self.verticalLayout.addWidget(self.label_name)

        self.lineEdit_name = QLineEdit(self.centralwidget)
        self.lineEdit_name.setObjectName(u"lineEdit_name")

        self.verticalLayout.addWidget(self.lineEdit_name)

        self.label_book = QLabel(self.centralwidget)
        self.label_book.setObjectName(u"label_book")

        self.verticalLayout.addWidget(self.label_book)

        self.lineEdit_book = QLineEdit(self.centralwidget)
        self.lineEdit_book.setObjectName(u"lineEdit_book")

        self.verticalLayout.addWidget(self.lineEdit_book)

        self.label_period = QLabel(self.centralwidget)
        self.label_period.setObjectName(u"label_period")

        self.verticalLayout.addWidget(self.label_period)

        self.comboBox_period = QComboBox(self.centralwidget)
        self.comboBox_period.addItem("")
        self.comboBox_period.addItem("")
        self.comboBox_period.addItem("")
        self.comboBox_period.setObjectName(u"comboBox_period")

        self.verticalLayout.addWidget(self.comboBox_period)

        self.pushButton_issue = QPushButton(self.centralwidget)
        self.pushButton_issue.setObjectName(u"pushButton_issue")

        self.verticalLayout.addWidget(self.pushButton_issue)

        self.label_result = QLabel(self.centralwidget)
        self.label_result.setObjectName(u"label_result")

        self.verticalLayout.addWidget(self.label_result)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u0411\u0438\u0431\u043b\u0438\u043e\u0442\u0435\u043a\u0430 \u2014 \u0432\u044b\u0434\u0430\u0447\u0430 \u043a\u043d\u0438\u0433", None))
        self.label_title.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0434\u0430\u0447\u0430 \u043a\u043d\u0438\u0433 \u0432 \u0431\u0438\u0431\u043b\u0438\u043e\u0442\u0435\u043a\u0435", None))
        self.label_name.setText(QCoreApplication.translate("MainWindow", u"\u0418\u043c\u044f \u0447\u0438\u0442\u0430\u0442\u0435\u043b\u044f", None))
        self.label_book.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0437\u0432\u0430\u043d\u0438\u0435 \u043a\u043d\u0438\u0433\u0438", None))
        self.label_period.setText(QCoreApplication.translate("MainWindow", u"\u0421\u0440\u043e\u043a \u0432\u044b\u0434\u0430\u0447\u0438", None))
        self.comboBox_period.setItemText(0, QCoreApplication.translate("MainWindow", u"7 \u0434\u043d\u0435\u0439", None))
        self.comboBox_period.setItemText(1, QCoreApplication.translate("MainWindow", u"14 \u0434\u043d\u0435\u0439", None))
        self.comboBox_period.setItemText(2, QCoreApplication.translate("MainWindow", u"30 \u0434\u043d\u0435\u0439", None))

        self.pushButton_issue.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u0434\u0430\u0442\u044c \u043a\u043d\u0438\u0433\u0443", None))
        self.label_result.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0434\u0435\u0441\u044c \u043f\u043e\u044f\u0432\u0438\u0442\u0441\u044f \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442", None))
    # retranslateUi

