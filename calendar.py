import sys
import datetime
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QGridLayout

app = QApplication(sys.argv)
window = QWidget()

grid = QGridLayout()
window.setLayout(grid)

today = datetime.date.today()
first_day = today.replace(day=1)
start = first_day - datetime.timedelta(days=first_day.weekday())

days_list = [(start + datetime.timedelta(days=i)).day for i in range(42)]

for i in range(len(days_list)):
    dateButton = QPushButton(str(days_list[i]))
    grid.addWidget(dateButton, i // 7, i % 7)

window.show()
sys.exit(app.exec())