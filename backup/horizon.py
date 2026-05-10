import sys
import os
from PySide6.QtWidgets import  QVBoxLayout, QWidget, QPushButton, QLabel, QLineEdit, QApplication, QWidget
from PySide6.QtWidgets import  QHBoxLayout, QFormLayout, QGridLayout, QFrame
from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import QSpacerItem, QSizePolicy
from PySide6.QtCore import Qt
from PySide6.QtCore import Signal
from PySide6.QtGui import QFont
import seaborn





class HorizonWindow(QWidget):
    def __init__(self):
        super().__init__()
                
        #self.horizon_frame = QFrame() # container for all the layouts and drop down animation
        self.horizon_layout = QVBoxLayout() # layout the dropdown forecast panel
        self.forecast_frame = QFrame() # container for forecast information
        self.balance_frame = QFrame() # frame for holding the balnces layout and all the labels
        self.landscape_layout = QHBoxLayout() # layout for the horizontal arangement of the horizon panel
        self.forecast_layout = QVBoxLayout()  #layout for the forecat frame
        self.balance_layout = QHBoxLayout() # layout for the balance frame

        self.amount__map = {
            "goal_amount" : QLabel("100.00"),
            "savings_amount" :  QLabel('50.00'),
            "current_savings" : QLabel("50.00"),
            "checking_amount" : QLabel("1000.09")      

        }

        self.account_map = {
            "goal_label" : QLabel('Goal:'),
            "saving_label" :  QLabel('Savings:'),
            "current_savings_label" :  QLabel("This month:"),
            "checking_label" : QLabel("Checking:"),   

        }

        # # Inside HorizonWindow
        # self.forecast_layout.addWidget(self.forecast_frame)
        # self.balance_layout.addWidget(self.balance_frame)

        # self.landscape_layout.addLayout(self.forecast_layout)
        # self.landscape_layout.addLayout(self.balance_layout)

        # self.horizon_layout.addLayout(self.landscape_layout)
        # self.setLayout(self.horizon_layout)  # <-- this is key now




        # self.forecast_layout.addWidget(self.forecast_frame)
        # self.balance_layout.addWidget(self.balance_frame)
        self.forecast_frame.setLayout(self.forecast_layout)
        self.balance_frame.setLayout(self.balance_layout)
       
        #landscape_layout.addLayout(forecast_button_layout)
        self.landscape_layout.addWidget(self.forecast_frame)
        self.landscape_layout.addWidget(self.balance_frame)

        # set a horizontal laout for the contents of the horizon
        self.horizon_layout.addLayout(self.landscape_layout)
        self.setLayout(self.horizon_layout)

        self.horizon_layout.setAlignment(Qt.AlignTop)
        self.horizon_layout.setContentsMargins(10, 20, 10, 10) 
        self.balance_layout.setAlignment(Qt.AlignRight| Qt.AlignTop)
        self.horizon_layout.addStretch()
        self.set_horizon_style(self.amount__map, self.account_map)
        #self.full_horizon_height = self.sizeHint().height()
        self.set_balance_frame()
        
    
    
    def set_horizon_style(self, labels, values):
        
        for name, label in labels.items():
            label.setStyleSheet("""
                QLabel {
                    font-size: 24px;
                    font-weight: bold;
                    font-family: 'Arial';
                    color: white;
                    }
    
            """)

        for name, value in values.items():

            value.setStyleSheet("""
                QLabel {
                    font-size: 24px;
                    font-weight: bold;
                    font-family: Arial;
                    color: gold;
                    }
    
            """)



    def set_balance_frame(self):
        account_list = []
        amount_list = []
        for name, account in self.account_map.items():
            account_list.append(account)
        for name, amount in self.amount__map.items():
            amount_list.append(amount)

        pair_list = list(zip(account_list, amount_list))
        for index, pair in enumerate(pair_list, start = 0):
            pair_widget = QWidget()
            pair_layout = QHBoxLayout()
            account_widget = pair[0]
            amount_widget = pair[1]
            pair_layout.addWidget(account_widget)
            pair_layout.addWidget(amount_widget)
            pair_widget.setLayout(pair_layout)

            self.balance_layout.addWidget(pair_widget)