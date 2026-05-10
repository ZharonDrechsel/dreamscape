#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Office Module - Financial Development Application
Author: Zharon Drechesel
Date: 2023-10-01
Version: 1.0.0

Accounts View for the office accounts display.  
"""


## import widgets
from PySide6.QtWidgets import (QWidget, QFrame, QLabel, QLineEdit, QPushButton) 

## import layouts
from PySide6.QtWidgets import (QHBoxLayout, QStackedLayout, QSizePolicy, QVBoxLayout, QGridLayout, QSpacerItem)

## import components
from PySide6.QtCore import Qt, QPoint, Signal, QRect, QPropertyAnimation, QEasingCurve, QSize
from functools import partial

## local packages
from ...gui.components.slips import BalanceCard
from ...gui.account_balance_update_form import AccountBalanceUpdateForm # type: ignore # AccountBalanceUpdateForm 
from ...gui.components.form import NewTransactionEntryRequest
from .expenseview import ExpenseView
from .income_category_view import IncomeLedger # type: ignore


class CashFlowView(QWidget):
    """
    Accounts View Module is a mulitpurpose view that is populated by account information.  The module
    categorizes and dislayes key value pairs.

    Structure:  Q grid layout
    """
    revealed = False
    def __init__(self, files):
        super().__init__()
        self.files= files
        
        #========================================#
        # Initialize wigets and layouts
        #========================================#

        self.main_layout = QVBoxLayout()
        self.nav_layout = QHBoxLayout()
        self.flow_stack = QStackedLayout()
        self.expense_view = ExpenseView(files=self.files)
        self.nav_widget = QWidget()
        self.income_view = IncomeLedger(files=self.files)
        # self.views = {'expenses': ExpenseView(files=self.files), 'incomes': IncomeLedger(files=self.files)}
        self.page1=QPushButton('Incomes')
        self.page2=QPushButton('Expenses')

        self.page1.clicked.connect(lambda: self.flow_stack.setCurrentIndex(0))
        self.page2.clicked.connect(lambda: self.flow_stack.setCurrentIndex(1))

        self.nav_layout.addWidget(self.page1)
        self.nav_layout.addWidget(self.page2)
        self.nav_widget.setLayout(self.nav_layout)
        self.main_layout.addWidget(self.nav_widget)

        #=========================================#
        # Initialize the account view and button
        #=========================================#
        self.flow_stack.addWidget(self.expense_view)
        self.flow_stack.addWidget(self.income_view)

        self.main_layout.addLayout(self.flow_stack)
   
        self.setLayout(self.main_layout)

    # def sizeHint(self):
    #     return QSize(800, 500)

