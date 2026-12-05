import sys
import datetime #импорт
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QRadioButton, QTextEdit, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout)
import pandas as pd


class Functions:
    def saveTextAndWriteIntoListWidget(self, inputText: QTextEdit,
                                       dateButton: QPushButton,  
                                       listWidget: QListWidget):
        text = inputText.toPlainText()
        date = dateButton.text()
        
        # date = dateButton.text()
        # df = pd.DataFrame()

        listWidget.addItem(text)