## import widgets
from PySide6.QtWidgets import (QScrollArea, QFrame, QLabel, QLineEdit, QPushButton) 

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
        self.setObjectName("income_ledger")
        self.incomes = self.data_stream.file_manager.file_cabinet.income_folder['income']
        print("Gettting incoms for the incomeledger: ")
        print(self.incomes[0] if self.incomes else 'no incomes')
        #========================================#
        # Initialize wigets and layouts
        #========================================#
        self.main_layout = QVBoxLayout() # full vertical layout
        self.income_stack = QStackedLayout()
        self.income_scroll = QScrollArea()
        self.scroll_layout = QVBoxLayout()
        self.scroll_containter = QFrame()
        self.scroll_containter.setLayout(self.scroll_layout)
        self.income_scroll.setWidget(self.scroll_containter)
        self.income_scroll.setWidgetResizable(True)
        self.scroll_containter.setObjectName("income_scroll")
        self.scroll_containter.setStyleSheet("QFrame#income_scroll { background: transparent; border: none; }")
        self.income_scroll.setStyleSheet("background: transparent; border: none;")
        self.categories = {}
        # self.setProperty("class", "income_ledger")
        self.main_layout.addLayout(self.income_stack)
        self.income_stack.addWidget(self.income_scroll)
        # self.income_scroll.setStyleSheet(f"QFrame[class='income_source'] {{ border-top: 6px outset #4682b4; }}")
        self.setLayout(self.main_layout)
        self.fill_categories()

        # self.data_stream.set_income_view.connect(self.fill_categories)
        # self.categories['Salary'].setObjectName('incomes')
        # self.categories['Salary'].setStyleSheet(f"QFrame#incomes {{ border-top: 6px outset #0d1f3d; border-bottom: 2px ridge #0d1f3d; background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1, start: 0 #0f0f0f, stop: {self.height()} transparent);}}")
        # self.categories['Salary'].setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        # self.scroll_containter.setStyleSheet("""
        #     QFrame#scroll_containter { background: #0f0f0f; border: none; }
        #     QFrame { border-top: 6px outset #0d1f3d; }
        # """)


    def fill_categories(self):
            print()
            print('filling the income categories with the following incomes:')
            for index, income in enumerate(self.incomes, start = 0):
                safe_tag = income.tag.replace(" ", "_")
                view = IncomeSourceView(income.classification, safe_tag)
                print(f"found classification sof salar: {income.classification}")
                amount = income.net_amount
                status = income.status
                projections = income.occurrences
                print(f"The object name is : {view.objectName()}")
                # view.source = income.source
                # view.v_layout.addWidget(QLabel(f"{income.tag}_{income.classification}"))
                # view.setStyleSheet(f"QFrame#{safe_tag}_{income.classification} {{ border-top: 6px outset #0d1f3d; border-bottom: 2px ridge #0d1f3d; background: qlineargradient(x1: 0, y1: -70, x2: {view.width()}, y2: {view.height()}, stop: {view.width()} #0d1f3d, stop: {view.height()} transparent);}}")
                view.setStyleSheet(f"QFrame#{safe_tag}_{income.classification} {{ border-top: 6px outset #0d1f3d; border-bottom: 2px ridge #0d1f3d; background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1, stop: 0 transparent, stop: 1 #0d1f3d);}}")

                
                # view.setStyleSheet(f"QFrame#{safe_tag}_{income.classification} {{ background: #d1d1d1 }}")
                # self.categories['Salary'].setStyleSheet(f"QFrame#incomes {{ border-top: 6px outset #0d1f3d; border-bottom: 2px ridge #0d1f3d; background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 1, start: 0 #0f0f0f, stop: {self.height()} transparent);}}")
                view.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
                for index, (key, projection) in enumerate(projections.items(), start = 1):
                    view.add_income_card(income.source, projection.strftime("%B %d, %y"), amount, status, index)
                self.scroll_layout.addWidget(view)
                self.scroll_layout.addStretch()
                if f'{safe_tag}_{income.classification}' not in self.categories:
                    self.categories[f'{safe_tag}_{income.classification}'] = view


class IncomeSourceView(QFrame):
 
    """
    FixedExpenseCategoryView assembles fixed expense categories into a display view
    """
    test2 = Signal(bool)

    def __init__(self, classification = None, tag = None):
        super().__init__()
        # self.setFrameShape(QFrame.Shape.Panel)
        self.header_labels = {"source": QLabel("Source"), "expected": QLabel("Date Expected"), "projected" : QLabel("Projected Income"),
                        "received" : QLabel("Received"), "status": QLabel("Status")}

        self.classification = classification
        self.tag = tag
        self.setObjectName(f"{tag}_{classification}")
        self.setLineWidth(3)    
        self.v_layout = QVBoxLayout()
        self.income_grid = QGridLayout()
        self.top_layout = QHBoxLayout() # layout fro the projected incomes
        
        self.source = None
        self.setLayout(self.v_layout)
        self.v_layout.setAlignment(Qt.AlignTop)

        # self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Minimum)
        self.source_label = QLabel(f"{tag} - {classification}")
        self.source_label.setStyleSheet("font-family: 'Nexa'; background: transparent; font-size: 22px; font-weight: bold; color: #4682b4;")
        self.source_label.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        self.v_layout.addWidget(self.source_label, Qt.AlignLeft)
        self.top_layout.addWidget(self.header_labels['source'], 1, Qt.AlignLeft)
        self.header_labels['source'].setStyleSheet("font-family: 'Nexa'; font-size: 22px; font-weight: bold; color: #DCDCDC")
        self.header_labels['source'].setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        # self.header_labels['source'].setFixedWidth(75)
        for key, label in self.header_labels.items():
            if key != 'source':
                label.setStyleSheet("font-family: 'Nexa'; font-size: 22px; font-weight: bold; color: #DCDCDC")
                self.top_layout.addWidget(label, 1, Qt.AlignLeft)
                label.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
                # label.setFixedWidth(75)
        self.v_layout.addLayout(self.top_layout)
        # self.top_layout.setAlignment(Qt.AlignCenter)
        self.top_layout.setContentsMargins(5, 5, 5, 5)
        self.top_layout.setSpacing(25)

        
    def add_income_card(self, name, date, amount, status, index):
        """Adds an account to the grid layout"""
        row_frame = QFrame()
        row_blanket = QHBoxLayout()
        row_frame.setLayout(row_blanket)
        row_frame.setProperty("class", "income_card")
        income_label = QLabel(name)
        income_label.setStyleSheet("font-family: 'Nexa'; background: transparent; font-size: 20px; font-weight: bold; color: #DCDCDC;")
        actual_amount  = QLabel('pending')
        income_label.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        self.source = name
        safe_name = name.replace(" ", "_")
        row_frame.setObjectName(safe_name)
        # row_frame.setStyleSheet(f"QFrame#{safe_name} {{ border-top: ... }}")
        # row_frame.setStyleSheet(f"QFrame#{safe_name} {{ border-bottom: none; background: transparent;}}")

        # row_frame.setStyleSheet(f"QFrame#{safe_name} {{ border-top: 6px ridge #0d1f3d;  background: qlineargradient(x1: 0, y1: 0, x2: {row_frame.width()}, y2: {row_frame.height()}, stop: 0 #0f0f0f, stop: 1 transparent);}}")
        row_frame.setLineWidth(4)
        income_label.setFixedWidth(75)

        date_label = QLabel(date)
        date_label.setStyleSheet("font-family: 'Nexa'; font-size: 20px; font-weight: bold; color: #DCDCDC; background: transparent;")
        date_label.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        
        # actual_date= QLabel("not entered")
        # actual_date.setStyleSheet("font-size: 20px; color: gold;")
        # actual_date.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)

        amount = QLabel(f"${amount:.2f}")
        amount.setStyleSheet("font-family: 'Nexa'; font-size: 20px; color: gold; background: transparent;")
        amount.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        
        status = QLabel(f"{status}")
        status_frame = QFrame()
        status_layout = QHBoxLayout()
        status_frame.setLayout(status_layout)
        status.setStyleSheet("font-size: 20px; color: #DCDCDC; background: transparent;")

        status.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)

        row_blanket.addWidget(income_label, 1, Qt.AlignLeft)
        row_blanket.addWidget(date_label, 1, Qt.AlignLeft)
        row_blanket.addWidget(amount, 1, Qt.AlignLeft)
        row_blanket.addWidget(actual_amount, 1, Qt.AlignLeft)

        row_blanket.addWidget(status, Qt.AlignLeft)

        self.v_layout.addWidget(row_frame)
        

        row_blanket.setContentsMargins(5, 5, 5, 5)
        row_blanket.setSpacing(25)
        row_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Preferred)

        

    def __repr__(self):
        return f"ExpenseView(self.test2 = {self.test2} Signal) Expense View)"