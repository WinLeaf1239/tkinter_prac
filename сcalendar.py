import sys
import datetime
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox, QGridLayout, QTextEdit, QButtonGroup)

from functools import partial
from funcForApp import Functions

app = QApplication(sys.argv)
window = QWidget()

func = Functions()
grid = QGridLayout()
listWidged = QListWidget()
dateButton = QPushButton()
label = QLabel()
lineEdit = QTextEdit()
saveButton = QPushButton("Добавить")

days_names = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]

for i in range(len(days_names)):
    grid.addWidget(QLabel(days_names[i]), 0, i)

today = datetime.date.today()
first_day = today.replace(day=1)
start = first_day - datetime.timedelta(days=first_day.weekday())

days_list = [(start + datetime.timedelta(days=i)).day for i in range(42)]

button_group = QButtonGroup(window)

for i in range(len(days_list)):
    dateButton = QPushButton(str(days_list[i]))
    dateButton.setCheckable(True)
    grid.addWidget(dateButton, i // 7 + 1, i % 7)

    button_group.addButton(dateButton)

active_btn = button_group.checkedButton()

if active_btn is not None:
    print("Нажата кнопка с числом:", active_btn.text())
else:
    print("Ни одна дата ещё не выбрана")

# saveButton.clicked.connect(partial(func.saveTextAndWriteIntoListWidget, lineEdit, listWidged))

# print(lineEdit.toPlainText())

grid.addWidget(label)
window.resize(400,400)
grid.addWidget(listWidged, 7, 0 , 2, 7)
grid.addWidget(lineEdit, 10, 0, 1, 5)
grid.addWidget(saveButton, 10, 5, 1, 2)
window.setLayout(grid)
window.show()
sys.exit(app.exec())