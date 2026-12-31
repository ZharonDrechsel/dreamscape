## import widgets
from PySide6.QtWidgets import (QWidget, QFrame, QLabel, QLineEdit, QPushButton) 

## import layouts
from PySide6.QtWidgets import (QHBoxLayout, QStackedLayout, QSizePolicy, QVBoxLayout, QGridLayout, QSpacerItem)

## import components
from PySide6.QtCore import Qt, QPoint, Signal, QRect, QPropertyAnimation, QEasingCurve, QSize
from functools import partial


class IncomeFlow(QFrame):

    revealed = False
    def __init__(self, files):
        super().__init__()
        self.data_stream = files
        
        #========================================#
        # Initialize wigets and layouts
        #========================================#
        self.main_layout = QVBoxLayout()
        self.expense_container = QWidget()  ## container for all account views
        self.top_layout = QHBoxLayout()
        self.bottom_layout = QHBoxLayout()
        self.v_layout = QVBoxLayout()
        self.bills_widget = QWidget()
        self.bills_widget.setLayout(self.v_layout)
        self.expense_stack = QStackedLayout()
        self.expense_stack.addWidget(self.bills_widget)
 
        # self.setMaximumWidth(1200)
        # self.setMaximumHeight(600)

        # self.fixed_expenses = FixedExpenseCategoryView()
        self.categories = {}
        self.main_layout.addLayout(self.expense_stack)
        self.setLayout(self.main_layout)
        
        self.define_exepense()
        self.fill_categories()
        # self.expense_stack.addWidget(self.fixed_expenses)

    def fill_categories(self):
        """Fill the account views with data from the file manager"""
        if self.data_stream.file_manager.file_cabinet.incomes_folder['incomes']:
            bills = self.data_stream.file_manager.file_cabinet.expenses_folder['incomes']

            for index, expense in enumerate(bills, start = 0):
                source = expense.source
                classification = expense.classificationzzz
                amount = expense.payment
                day = expense.due_date
                status = expense.status
                row = self.categories[expense.name].add_expense_card(expense.name, day, amount, status)
                self.v_layout.addWidget(row)
                print(f"bill info: {bills}")
                print(amount)
                print(day)
                print(status)
            

    def define_exepense(self):
        if self.data_stream:
            bills = self.data_stream.file_manager.file_cabinet.expenses_folder['monthly_bills']
            if bills:
                for item in bills:
                    expense = item.name
                    self.categories[expense] = FixedExpenseView()
                print(repr(self.categories[expense]))
            else:
                print("No expense data to load!")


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
        self.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)  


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
        bill_label.setStyleSheet("font-family: 'Georgia'; font-size: 22px; font-weight: bold; color: #4682b4")
        bill_label.setMaximumHeight(60)
        # label.setMaximumWidth(40)
        # label.setAlignment(Qt.AlignLeft)
        row_frame.setObjectName(expense)
        # row_frame.setStyleSheet("QFrame#{expense} ")
        row_frame.setFrameShape(QFrame.Panel)
        row_frame.setFrameShadow(QFrame.Raised)
        row_frame.setFrameStyle


        # shadow = QGraphicsDropShadowEffect()
        # shadow.setBlurRadius(20)
        # shadow.setOffset(3, 3)
        # shadow.setColor(QColor(0, 0, 0, 120))
        # frame.setGraphicsEffect(shadow)


        date_label = QLabel(date)
        date_label.setStyleSheet("font-family: 'Georgia'; font-size: 22px; font-weight: bold; color: #4682b4")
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

        # self.category_layout.addWidget(row_frame)
        return row_frame

    def __repr__(self):
        return f"ExpenseView(self.test2 = {self.test2} Signal) Expense View)"