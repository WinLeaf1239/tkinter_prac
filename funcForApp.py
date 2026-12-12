import sys
import datetime #импорт
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QRadioButton, QTextEdit, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout, QAbstractButton)
import pandas as pd
import os
import csv


class Functions:
    def __init__(self):
        self.todayMonth = datetime.date.today().month
        self.todayYear = datetime.date.today().year


    def saveTextAndWriteIntoListWidget(self, inputText: QLineEdit,
                                       dateButton: QAbstractButton):
        text = inputText.text()
        date = dateButton.text()
        df = pd.DataFrame({'Date' : [date], 'Text' : [text]})
        df.to_csv('dateText.csv', index=False, mode="a", sep=",", header=not os.path.isfile("dateText.csv"))
        inputText.clear()

    def getInformationFromCsv(self, date: QAbstractButton, 
                              listWidget: QListWidget):
        try:
            listWidget.clear()
            df = pd.read_csv('dateText.csv', index_col='Date')
            dateText = df.loc[int(date.text())]
            allText = dateText['Text']
            
            if isinstance(allText, pd.Series):
                for item in allText:
                    listWidget.addItem(item)
            else:
                listWidget.addItem(allText)
                
        except Exception as e:
            print(e)
            listWidget.clear()

    def changeMonths(self, step: int):
        self.todayMonth += step
        if self.todayMonth == 0:
            self.todayMonth = 12
            self.todayYear -= 1
        elif self.todayMonth == 13:
            self.todayMonth = 1
            self.todayYear += 1

        listMonths = ['Декабрь', 'Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']
        return listMonths[self.todayMonth] + ' ' + str(self.todayYear)
        
        