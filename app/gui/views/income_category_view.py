## import widgets
from PySide6.QtWidgets import (QWidget, QFrame, QLabel, QLineEdit, QPushButton) 

## import layouts
from PySide6.QtWidgets import (QHBoxLayout, QStackedLayout, QSizePolicy, QVBoxLayout, QGridLayout, QSpacerItem)

## import components
from PySide6.QtCore import Qt, QPoint, Signal, QRect, QPropertyAnimation, QEasingCurve, QSize
from functools import partial
from datetime import date, datetime, timedelta


class IncomeLedger(QFrame):

    revealed = False
    def __init__(self, files):
        super().__init__()
        self.data_stream = files
        self.incomes = self.data_stream.file_manager.file_cabinet.income_folder['income']

        #========================================#
        # Initialize wigets and layouts
        #========================================#
        self.main_layout = QVBoxLayout() # full vertical layout
        self.income_stack = QStackedLayout()

        self.categories = {'Salary': IncomeSourceView(), 'Freelance': IncomeSourceView(), 'Investments': IncomeSourceView()}
        self.main_layout.addLayout(self.income_stack)
        self.setLayout(self.main_layout)
        self.fill_categories()
        


    def fill_categories(self):
            print()
            print('filling the income categories with the following incomes:')
            for index, income in enumerate(self.incomes, start = 0):
                if income.classification == 'salary':
                    print(f"found classification sof salar: {income.classification}")
                    amount = income.net_amount
                    day =income.next_occurrence.strftime("%B %d, %Y")
                    status = income.status
                    projections = income.occurrences
                    for key, projection in projections.items():
                        self.categories['Salary'].add_income_card(income.source, projection.strftime("%B %d, %y"), amount, status)
                    self.income_stack.addWidget(self.categories['Salary'])
       


class IncomeSourceView(QFrame):
 
    """
    FixedExpenseCategoryView assembles fixed expense categories into a display view
    """
    test2 = Signal(bool)

    def __init__(self):
        super().__init__()
        self.setFrameShape(QFrame.Shape.Panel)
        self.header_labels = {"source": QLabel("Source"), "expected": QLabel("Date Expected"), "projected" : QLabel("Projected Income"),
                        "received" : QLabel("Received"), "paydate":  QLabel("Date Received"), "status": QLabel("Status")}


        self.setLineWidth(3)    
        self.v_layout = QVBoxLayout()
        
        self.top_layout = QHBoxLayout() # layout fro the projected incomes
        # self.bottom_layout = QHBoxLayout() # layout for the actual incomes

        # self.h_frame = QFrame()
        # self.h_layout = QHBoxLayout()
        
        # self.h_frame.setFrameShape(QFrame.HLine)
        # self.h_frame.setFrameShadow(QFrame.Raised)
        # self.h_frame.setLineWidth(200)

        # self.h_frame.setMidLineWidth(2) 
        # self.h_layout.addWidget(self.h_frame)
        
        # self.v_layout.addLayout(self.top_layout)
        # self.v_layout.addWidget(self.h_frame, 1)
        # self.v_layout.addLayout(self.bottom_layout)
        
        # self.projected_income_layout = QVBoxLayout() # mji'm not scertainwhat this is for.
        # self.top_layout.addLayout(self.projected_income_layout, 1)
        # temp_label =QLabel("Income Source")
        # temp_label.setStyleSheet("font-family: 'Georgia'; font-size: 26px; font-weight: bold; color: #32cd32")
        # self.top_layout.addWidget(temp_label, 1)
        
        # self.actual_income_layout = QVBoxLayout()
        
        # note_label = QLabel('This is a test label...')
        # note_label.setStyleSheet("font-family: 'Georgia'; font-size: 26px; font-weight: bold; color: #32cd32")
        # self.bottom_layout.addWidget(note_label, 1)
        # self.bottom_layout.addLayout(self.actual_income_layout, 1)

        self.setLayout(self.v_layout)
        # self.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)  
        self.v_layout.setAlignment(Qt.AlignTop)
        # self.projected_income_layout.setContentsMargins(10, 10, 10, 10)
        # self.projected_income_layout.setSpacing(5)
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Minimum)

        for label in self.header_labels.values():
            label.setStyleSheet("font-family: 'Cabin'; font-size: 22px; font-weight: bold; color: #DCDCDC")
            self.top_layout.addWidget(label)

        self.v_layout.addLayout(self.top_layout)
    def add_income_card(self, name, date, amount, status):
        """Adds an account to the grid layout"""
        row_frame = QFrame()
        row_blanket = QHBoxLayout()
        row_frame.setLayout(row_blanket)
        # actual_frame = QFrame()
        # actual_blanket = QHBoxLayout()
        # actual_frame.setLayout(actual_blanket)
       
        # a_seperator = QFrame()
        # b_seperator = QFrame()
        # a_seperator.setFrameShape(QFrame.VLine)
        # a_seperator.setLineWidth(2)
        # b_seperator.setFrameShape(QFrame.VLine)
        # b_seperator.setLineWidth(2)
        # c_seperator = QFrame()
        # c_seperator.setFrameShape(QFrame.VLine)
        # c_seperator.setLineWidth(2)


        income_label = QLabel(name)
        income_label.setStyleSheet("font-family: 'Cabin'; font-size: 20px; font-weight: bold; color: #DCDCDC")
        # income_label.setMaximumHeight(60)
        # actual_income = QLabel(name)
        # actual_income.setStyleSheet("font-family: 'Georgia'; font-size: 22px; font-weight: bold; color: #DCDCDC")
        actual_amount  = QLabel('pending')
        # income_label.setMaximumWidth(80)
        income_label.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        row_frame.setObjectName(name)
        row_frame.setStyleSheet(f"QFrame#{name} {{ border-top: 6px ridge #0d1f3c; background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1, stop: 0 #0f0f0f, stop: 1 transparent);}}")
        # row_frame.setFrameShape(QFrame.Box)
        # row_frame.setFrameShadow(QFrame.Raised)
        row_frame.setLineWidth(4)
    
        # row_frame.setFrameStyle


        # shadow = QGraphicsDropShadowEffect()
        # shadow.setBlurRadius(20)
        # shadow.setOffset(3, 3)
        # shadow.setColor(QColor(0, 0, 0, 120))
        # frame.setGraphicsEffect(shadow)


        date_label = QLabel(date)
        date_label.setStyleSheet("font-family: 'Cabin'; font-size: 20px; font-weight: bold; color: #DCDCDC")
        # date_label.setMaximumHeight(80)
        # date_label.setMaximumWidth(80)
        date_label.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)

        actual_date= QLabel("not entered")
        actual_date.setStyleSheet("font-size: 20px; color: gold;")
        actual_date.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)

        amount = QLabel(f"${amount:.2f}")
        amount.setStyleSheet("font-size: 20px; color: gold;")
        # amount.setMaximumHeight(60)
        # amount.setMinimumWidth(80)
        amount.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        
        status = QLabel(f"{status}")
        status_frame = QFrame()
        status_layout = QHBoxLayout()
        status_frame.setLayout(status_layout)
        status.setStyleSheet("font-size: 20px; color: #DCDCDC;")
        # status_frame.setFrameShape(QFrame.Panel)
        # status_frame.setFrameShadow(QFrame.Sunken)
        # status_frame.setLineWidth(2)
        # status.setMaximumHeight(60)
        # status.setMinimumWidth(80)
        status.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)

        row_blanket.addWidget(income_label)
        row_blanket.addWidget(date_label)
        row_blanket.addWidget(amount)
        row_blanket.addWidget(actual_amount)
        row_blanket.addWidget(actual_date)
        status_layout.addWidget(status)
        # row_blanket.addWidget(status_frame)

        self.v_layout.addWidget(row_frame)
        # self.projected_income_layout.addWidget(status_frame)
        # return row_frame
        row_blanket.setContentsMargins(5, 5, 5, 5)
        row_blanket.setSpacing(25)
        row_frame.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        
        # actual_blanket.addWidget(actual_income)
        # actual_blanket.addWidget(actual_date)
        # actual_blanket.addWidget(actual_amount)
        # actual_frame.setLayout(actual_blanket)
        # actual_frame.setObjectName(name)
        # actual_frame.setStyleSheet(f"QFrame#{name} {{ border-top: 6px ridge #0d1f3c; background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1, stop: 0 #0f0f0f, stop: 1 transparent);}}")
        # self.actual_income_layout.addWidget(actual_frame)
        # actual_blanket.setContentsMargins(5, 5, 5, 5)
        # actual_blanket.setSpacing(25)
        # actual_blanket.setAlignment(Qt.AlignTop)
        #  row_frame.setFrameShape(QFrame.Panel)
        # row_frame.setFrameShape(QFrame.Box)
        # row_frame.setFrameShadow(QFrame.Sunken)
        # row_frame.setLineWidth(6)

    def __repr__(self):
        return f"ExpenseView(self.test2 = {self.test2} Signal) Expense View)"