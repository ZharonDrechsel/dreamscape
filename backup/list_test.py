import sys
import os
from PySide6.QtWidgets import  QVBoxLayout, QWidget, QPushButton, QLabel, QLineEdit, QApplication
from PySide6.QtWidgets import  QHBoxLayout, QFormLayout, QGridLayout, QFrame
from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import QSpacerItem, QSizePolicy
from PySide6.QtCore import Qt
from PySide6.QtCore import Signal
from PySide6.QtGui import QFont
import seaborn




# checking = 'Alice'
# saving = 120
# cash = 20

# my_list = [checking, saving, cash]

# for name, value in enumerate(my_list, start = 0):
#     print(name)
#     print(value)

#app = QApplication(sys.argv)
    #app.setStyleSheet('''background_color : #00000''')
    


    #main_window.setGeometry(100, 100, 1900, 1080)
    # main_window.show()
    # sys.exit(app.exec())





# amount__map = {
#     "goal_amount" : QLabel("100.00"),
#     "savings_amount" :  QLabel('50.00'),
#     "current_savings" : QLabel("50.00"),
#     "checking_amount" : QLabel("1000.09")

    

# }

# account_map = {
#     "goal_label" : QLabel('Goal:'),
#     "saving_label" :  QLabel('Savings:'),
#     "current_savings_label" :  QLabel("This month:"),
#     "checking_label" : QLabel("Checking:"),   

# }


    # for name, value in label_map.items():
    #     pass
    # balance_layout.addWidget(balance_frame)
    # horizon_layout.addLayout(balance_layout)
    # page_layout.addLayout(horizon_layout)

# account_list = []
# amount_list = []

# for name, account in account_map.items():
#     account_list.append(account)

# for name, amount in amount__map.items():
#     amount_list.append(amount)

# new_list = zip(account_list, amount_list)
# print(new_list)


# test = [1, 2, 3, 4]
# test2 = [5, 6, 7]

# new = zip[test, test2]
# print(new)

a = [1, 2, 3]
b = [5, 6, 7]
c = a + b
print(c)