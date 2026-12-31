## import widgets
from PySide6.QtWidgets import (QWidget, QFrame, QLabel, QLineEdit, QPushButton) 

## import layouts
from PySide6.QtWidgets import (QHBoxLayout, QStackedLayout, QSizePolicy, QVBoxLayout, QGridLayout, QSpacerItem)

## import components
from PySide6.QtCore import Qt, QPoint, Signal, QRect, QPropertyAnimation, QEasingCurve, QSize
from functools import partial


class ExpenseView(QFrame):

    revealed = False
    def __init__(self, files):
        super().__init__()
        self.data_stream = files
        
        #========================================#
        # Initialize wigets and layouts
        #========================================#
        self.main_layout = QVBoxLayout()
        self.expense_container = QWidget()  ## container for all account views
        self.h_layout = QHBoxLayout()
        self.expense_stacke = QStackedLayout(self)
        # self.test_layout.addLayout(self.other_layout)
 
        self.setMaximumWidth(1200)
        self.setMaximumHeight(600)

        self.categories = {}

        self.setLayout(self.main_layout)
        self.define_categories()
        self.fill_categories()

    def fill_categories(self):
        """Fill the account views with data from the file manager"""
        bills = self.data_stream.file_manager.get_fixed_bills()
        if self.data_stream.file_manager.file_cabinet.expense_folder['fixed_expenses']:
            for index, (name, account) in enumerate(bills.items(), start = 0):
                self.categories[bills['bill']].add_account(name, index)

    def define_categories(self):
        if self.data_stream.file_manager.file_cabinet.expense_folder['bills']:
            bills = self.data_stream.file_manager.get_fixed_bills()
            expense = bills['bill']
            date = bills['date']
            amount = bills['amount']
            self.categories[expense] = FixedExpenseCategoryView(expense)

class FixedExpenseCategoryView(QFrame):
 
    """
    FixedExpenseCategoryView assembles fixed expense categories into a display view
    """
    test2 = Signal(bool)

    def __init__(self, category_name):
        super().__init__()
        self.setObjectName(f"{category_name}_frame")
        self.setFrameShape(QFrame.Shape.Panel)

        self.setLineWidth(3)    

        self.category_layout = QVBoxLayout()
        self.entries = QVBoxLayout()

        self.setLayout(self.category_layout)
        self.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)  


    def add_account(self, expense, date, amont):
        """Adds an account to the grid layout"""
        row_frame = QFrame()
        row_blanket = QHBoxLayout()
        row_frame.set_layout()

        a_seperator = QFrame()
        b_seperator = QFrame()
        a_seperator.setFrameShape(QFrame.VLine)
        a_seperator.setLineWidth(2)
        b_seperator.setFrameShape(QFrame.VLine)
        b_seperator.setLineWidth(2)

        bill_label = QLabel(expense)
        bill_label.setStyleSheet("font-family: 'Georgia'; font-size: 14px; font-weight: bold; color: #4682b4")
        bill_label.setMaximumHeight(60)
        # label.setMaximumWidth(40)
        # label.setAlignment(Qt.AlignLeft)

        date_label = QLabel(date)
        date_label.setStyleSheet("font-family: 'Georgia'; font-size: 14px; font-weight: bold; color: #4682b4")
        date_label.setMaximumHeight(60)

        amount = QLabel(f"${amount}")
        amount.setStyleSheet("font-size: 16px; color: gold;")
        amount.setMaximumHeight(60)
        amount.setMinimumWidth(80)
        
        row_blanket.addWidget(bill_label)
        row_blanket.addWidget(a_seperator)
        row_blanket.addWidget(date_label)
        row_blanket.addWidget(b_seperator)
        row_blanket.addWidget(amount)

        self.category_layout.addWidget(row_blanket)

