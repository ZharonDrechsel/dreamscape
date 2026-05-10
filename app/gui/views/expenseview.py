## import widgets
import datetime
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
        self.v_layout = QVBoxLayout()

        self.expense_stack = QStackedLayout()

        self.categories = {'fixed': FixedExpenseView()}
        self.main_layout.addWidget(QLabel("Expenses Overview"))
        self.main_layout.addLayout(self.expense_stack)
        self.setLayout(self.main_layout)
        self.options_buttons = [QPushButton(key) for key in self.categories.keys()]
        self.make_sections()
        self.fill_categories()
        # self.expense_stack.addWidget(self.categories['fixed'])

    def make_sections(self):
        for i, (category, item) in enumerate(self.categories.items(), start = 0):
            self.expense_stack.addWidget(item)


    def fill_categories(self):
        """Fill the account views with data from the file manager"""
        if self.data_stream.file_manager.file_cabinet.expenses_folder['monthly_bills']:
            bills = self.data_stream.file_manager.file_cabinet.expenses_folder['monthly_bills']

            for index, expense in enumerate(bills, start = 0):
                amount = expense.payment
                day = expense.due_date.strftime("%B %d, %Y")
                status = expense.status
                self.categories['fixed'].add_expense_card(expense.name, day, amount, status)



class FixedExpenseView(QFrame):
 
    """
    FixedExpenseCategoryView assembles fixed expense categories into a display view
    """
    test2 = Signal(bool)

    def __init__(self):
        super().__init__()
        self.setFrameShape(QFrame.Shape.Panel)

        self.setLineWidth(3)    
        self.category_layout = QVBoxLayout()
        self.entries = QVBoxLayout()

        self.setLayout(self.category_layout)
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Minimum)
        self.category_layout.setAlignment(Qt.AlignTop)
    def add_expense_card(self, expense, date, amount, status):
        """Adds an account to the grid layout"""
        row_frame = QFrame()
        row_blanket = QHBoxLayout()
        row_frame.setLayout(row_blanket)

        a_seperator = QFrame()
        b_seperator = QFrame()
        a_seperator.setFrameShape(QFrame.VLine)
        a_seperator.setLineWidth(2)
        b_seperator.setFrameShape(QFrame.VLine)
        b_seperator.setLineWidth(2)
        c_seperator = QFrame()
        c_seperator.setFrameShape(QFrame.VLine)
        c_seperator.setLineWidth(2)


        bill_label = QLabel(expense)
        bill_label.setStyleSheet("font-family: 'Public Sans'; font-size: 22px; font-weight: bold; color: #4682b4")
        bill_label.setMaximumHeight(60)

        row_frame.setObjectName(expense)
        # row_frame.setFrameShape(QFrame.Panel)
        # row_frame.setFrameShadow(QFrame.Raised)
        # row_frame.setFrameStyle
        row_frame.setStyleSheet(f"QFrame#{expense} {{ border-top: 6px ridge #7C0D0E; background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1, stop: 0 #0f0f0f, stop: 1 transparent);}}")


        date_label = QLabel(date)
        date_label.setStyleSheet("font-family: 'Public Sans'; font-size: 22px; font-weight: bold; color: #4682b4")
        date_label.setMaximumHeight(60)

        amount = QLabel(f"${amount}")
        amount.setStyleSheet("font-size: 22px; color: gold;")
        amount.setMaximumHeight(60)
        amount.setMinimumWidth(80)
        
        status = QLabel(f"${status}")
        status.setStyleSheet("font-size: 22px; color: gold;")
        status.setMaximumHeight(60)
        status.setMinimumWidth(80)

        row_blanket.addWidget(bill_label)
        row_blanket.addWidget(date_label)
        row_blanket.addWidget(amount)
        row_blanket.addWidget(status)

        self.category_layout.addWidget(row_frame)


    def __repr__(self):
        return f"ExpenseView(self.test2 = {self.test2} Signal) Expense View)"