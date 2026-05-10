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
from PySide6.QtWidgets import (QWidget, QFrame, QLabel, QLineEdit, QScrollArea
) 

## import layouts
from PySide6.QtWidgets import (QHBoxLayout, QStackedLayout, QSizePolicy, QVBoxLayout, QGridLayout, QSpacerItem)

## import components
from PySide6.QtCore import Qt, QPoint, Signal, QRect, QPropertyAnimation, QEasingCurve, QSize
from functools import partial

## local packages
from ...gui.components.slips import BalanceCard
from ...gui.account_balance_update_form import AccountBalanceUpdateForm # type: ignore # AccountBalanceUpdateForm 
from ...gui.components.form import NewTransactionEntryRequest

class AccountView(QWidget):
    """
    Accounts View Module is a mulitpurpose view that is populated by account information.  The module
    categorizes and dislayes key value pairs.

    Structure:  Q grid layout
    """
    revealed = False
    def __init__(self, files):
        super().__init__()
        self.data_stream = files
        
        #========================================#
        # Initialize wigets and layouts
        #========================================#

        self.accounts_container = QWidget()  ## container for all account views
        self.test_layout = QHBoxLayout()
        self.accounts_scroll = QScrollArea()

  
        # self.other_layout = QVBoxLayout()
        self.accounts_stack = QStackedLayout(self)
        # self.test_layout.addLayout(self.other_layout)
        # self.setMaximumHeight(500)
        self.accounts_scroll.setWidgetResizable(True)
        self.accounts_scroll.viewport().setStyleSheet(" {background-color: transparent;} ")
        #=========================================#
        # Initialize the account view and button
        #=========================================#
   

        self.update_form = AccountBalanceUpdateForm()  
        # self.test = NewTransactionEntryRequest()
        print(f"SOURCE  {__name__}  method __init__")
        print(f"balance form sise hint  {self.update_form.sizeHint()}")
        for (classification, label), button in zip(self.update_form.account_types.items(), self.update_form.panel_buttons):
            button.clicked.connect(lambda _, c=classification: self.show_account_forms(c))

        self.update_form.update_accounts_button.clicked.connect(self.get_updates)


        #=========================================#
        # Setup the views and fill accounts
        #=========================================#
        
        self.categories = {
            "asset": AccountCategoryView("asset"),
            "liability": AccountCategoryView("liability"),
            "equity": AccountCategoryView("equity"),
            "income": AccountCategoryView("income"),
            "expense": AccountCategoryView("expense"),
        }

        self.fill_accounts()
        full_layout = QVBoxLayout()
        # first = QHBoxLayout()
        # second = QHBoxLayout()
        # third = QHBoxLayout()

        # first.addWidget(self.categories['asset'])
        # first.addWidget(self.categories['liability'])
        # second.addWidget(self.categories['expense'])
        # third.addWidget(self.categories['income'])
        # third.addWidget(self.categories['equity'])
        for name, view in self.categories.items():
            full_layout.addWidget(view)
        # full_layout.addLayout(first)
        # full_layout.addLayout(second)
        # full_layout.addLayout(third)

        h_widget = QFrame()
        h_widget.setLayout(full_layout)
        self.accounts_scroll.setWidget(h_widget)
        self.accounts_stack.addWidget(self.accounts_scroll)
        h_widget.setStyleSheet("QFrame {background: #0f0f0f}")
        
        # second.setAlignment(Qt.AlignLeft)
        self.accounts_stack.addWidget(self.accounts_scroll)
        self.accounts_stack.addWidget(self.update_form)
        # self.accounts_stack.addWidget(self.test)
        self.accounts_container.setLayout(self.accounts_stack)
        self.test_layout.addWidget(self.accounts_container)

        self.setLayout(self.test_layout)

        for key, v in self.categories.items():
            print(f"size hint fo  {key} category:  {v.sizeHint()}")



    
    
    def get_updates(self):
        """Get updates from the form entry"""
        data = self.update_form.pass_data(accounts = self.data_stream.file_manager.file_cabinet.accounts_folder['accounts'])
        self.data_stream.receive_form_request(data)


    def show_account_forms(self, classification):
        """Show the account update form for the specified classification"""
        self.update_form.show_account_update_fields(classification, self.data_stream.file_manager.file_cabinet.accounts_folder['accounts'])
    
    def update_balance(self):
        print("You have found the signal!!!")

    def fill_accounts(self):
        """Fill the account views with data from the file manager"""

        all_accounts = {'asset': [], 'liability': [], 'equity': [], 'income': [], 'expense': []}
        if self.data_stream.file_manager.file_cabinet.accounts_folder['accounts']:
            files = self.data_stream.file_manager.file_cabinet.accounts_folder['accounts']
            for index, acc in enumerate(files, start = 0):
                if acc.account_type in all_accounts and (acc.classificaton == 'personal' or acc.classificaton == 'dual'):
                    all_accounts[acc.account_type].append(acc)
        if all_accounts:
            for i, (name, type_accounts) in enumerate(all_accounts.items(), start = 0):
                self.seperate_account_types(type_accounts)
   
    def seperate_account_types(self, accounts):
        header_layout = QHBoxLayout()
        header_holder = QFrame()
        header_holder.setLayout(header_layout)
        
        account_type = accounts[0].account_type
        header_holder.setObjectName(f"{account_type}_card")
        # header_holder.setStyleSheet(f"QFrame#{account_type}_card" " {border-bottom: 2px solid white;")
        header_holder.setStyleSheet(
    f"QFrame#{account_type}_card {{ border-bottom: 2px solid white;}}"
)

        header = QLabel(account_type.capitalize())
        header_layout.setAlignment(Qt.AlignTop)
        # header.setAlignment(Qt.AlignTop)
        header.setStyleSheet("font-family: 'Nexa'; font-size: 22px; color: #d3a1c0; font-weight: bold;")
        header_layout.addWidget(header)
        self.categories[account_type].add_header(header_holder)
        for index, acc in enumerate(accounts):
            self.categories[acc.account_type].add_account(acc, index)


    def toggle_account_update_form(self):
        """
        Toggle the forecast dropdown window to show balances and updates.
        """
        self.animation = QPropertyAnimation(self.update_form, b"geometry")
        self.animation.setDuration(400)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        self.animation.stop()
        current_geometry = self.update_form.geometry()
        self.full_height = current_geometry.height() + self.update_form.height()
        
        if not self.revealed:
            start_geometry = current_geometry
            end_geometry = QRect(current_geometry.x(), current_geometry.y(), 
                            current_geometry.width(), 0)
            self.revealed = True
        else:
            start_geometry = current_geometry
            end_geometry = QRect(current_geometry.x(), current_geometry.y(), 
                            current_geometry.width(), self.full_height)
        
        self.animation.setStartValue(start_geometry)
        self.animation.setEndValue(end_geometry)
        self.animation.start()
        self.revealed = not self.revealed

    def refresh_accounts(self):

        
        all_accounts = {'asset': [], 'liability': [], 'equity': [], 'income': [], 'expense': []}
        if self.data_stream.file_manager.file_cabinet.accounts_folder['accounts']:
            files = self.data_stream.file_manager.file_cabinet.accounts_folder['accounts']
            for index, acc in enumerate(files, start = 0):
                if acc.account_type in all_accounts and (acc.classificaton == 'personal' or acc.classificaton == 'dual'):
                    all_accounts[acc.account_type].append(acc)
        if all_accounts:

            for i, (name, type_accounts) in enumerate(all_accounts.items(), start = 0):

                account_class = self.categories[name]
                account_class.clear_grid()
          
                for index, acc in enumerate(type_accounts, start = 0):
                    account_class.add_account(acc, index)
                    self.seperate_account_types(type_accounts)

                     
    def clear_layout(self, layout): 
        while layout.count(): 
            item = layout.takeAt(0) 
            widget = item.widget() 
            if widget is not None: 
                widget.deleteLater() 
                continue 
            child_layout = item.layout() 
            if child_layout is not None: 
                self.clear_layout(child_layout)
    

    def remove_layout(parent_layout, layout):
        for i in range(parent_layout.count()):
            item = parent_layout.itemAt(i)
            if item.layout() is layout:
                parent_layout.takeAt(i)
                return
            
    def delete_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
            elif item.layout():
                self.delete_layout(item.layout())

    def reset_accounts_grid(self, cat_layout, g_layout):
        # Remove old grid from parent
        self.remove_layout(cat_layout, g_layout)

        # Delete all children of the old grid
        self.delete_layout(self.accounts_grid)

        # Create a new grid
        self.accounts_grid = QGridLayout()

        # Add it back to the parent layout
        cat_layout.insertLayout(1, self.accounts_grid)

class AccountCategoryView(QFrame):
    """
    AccountCategoryView is a widget that displays a category of accounts.  It is a container for a grid layout of account cards.
    """
    test2 = Signal(bool)

    def __init__(self, category_name):
        super().__init__()
        self.setObjectName(f"{category_name}_frame")
        # self.setFrameShape(QFrame.Shape.Panel)
        # self.setLineWidth(3)    
        self.setStyleSheet(f"QFrame#{category_name}_frame " "{background: #0f0f0f; border-top: 5px outset #d3a1c0; border-right: 2px ridge #d3a1c0; border-left: 2px ridge #d3a1c0; border-bottom: 1px outset #d3a1c0; border-radius: 6px; padding: 2px}")
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        # self.setStyleSheet("QFramee {border-top: 5px outset #d3a1c0; border-right: 2px ridge #d3a1c0; border-left: 2px ridge #d3a1c0; border-bottom: 1px outset #d3a1c0; border-radius: 6px; padding: 2px}")
        self.section_layout = QHBoxLayout()

        self.category_layout = QVBoxLayout()
        self.accounts_grid = QGridLayout()
        # self.entries = QVBoxLayout()
        self.accounts_grid.setSpacing(10)
        self.accounts_grid.setHorizontalSpacing(30)
        # self.accounts_grid.setContentsMargins(10, 5, 10, 5)
        self.category_layout.setContentsMargins(5, 5, 5, 5)
        # self.category_layout.setAlignment(Qt.AlignCenter)

        # self.category_layout.addLayout(self.section_layout)
        # self.category_layout.addLayout(self.accounts_grid)
        # self.category_layout.addStretch()
        self.setLayout(self.category_layout)
        

            
    def add_account(self, account, index):
        """Adds an account to the grid layout"""

        balance_frame = QFrame()
        balance_layout = QHBoxLayout()
        balance_frame.setLayout(balance_layout)
        balance_frame.setObjectName(account.display_name)
        # balance_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        balance_frame.resize(QSize(300, 300))
        balance_frame.setMaximumHeight(400)
        label = QLabel(account.display_name)
        # section = QLabel(account.account_type)
        # section.setStyleSheet("font-family: 'Georgia'; font-size: 16px; font-weight: bold; color: black")
        # self.category_layout.addWidget(section)
        label.setStyleSheet("font-family: 'Nexa'; font-size: 18px; font-weight: bold; color: #4682b4")
        label.setMaximumHeight(40)
        amount = QLabel(f"${account.account_balance:.2f}")
        amount.setStyleSheet("font-family: 'Space Mono'; font-size: 18px; color: gold;")
        amount.setMaximumHeight(40)
        # amount.setMinimumWidth(80)
        balance_frame.setStyleSheet(f"QFrame#{account} {{background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1, stop: 0 #0f0f0f, stop: 1 transparent); border-bottom: 2px ridge black; border-top:6px ridge #0d1f3c;}}")
        # self.entries.addWidget(QLineEdit())
        # MAX_ROWS = 5
        # row = (index % MAX_ROWS)   +1       # Row cycles 0-5
        # col_group = index // MAX_ROWS 
        # col = (col_group  *2 ) +2   # Which column group (0, 1, 2...)
        balance_layout.addWidget(label)
        balance_layout.addWidget(amount)
        self.category_layout.addWidget(balance_frame)
        # self.accounts_grid.addWidget(label, row, col , alignment=Qt.AlignLeft| Qt.AlignTop)      # row first, then column
        # self.accounts_grid.addWidget(amount, row, col + 1, alignment=Qt.AlignLeft| Qt.AlignTop)
        # section = QLabel(account.account_type)
        # section.setStyleSheet("font-family: 'Georgia'; font-size: 16px; font-weight: bold; color: black")
        # self.section_layout.addWidget(section)

    # def clear_grid(self):
    #     while self.accounts_grid.count():
    #         item = self.accounts_grid.takeAt(0)
    #         widget = item.widget()
    #         if widget is not None:
    #             widget.deleteLater()

    def add_header(self, name):
        self.accounts_grid.addWidget(name, 0, 0, 1, 10)
        self.accounts_grid.setColumnStretch(0, 2)
        


    

        # row_frame.mousePressEvent =  partial(self.show_popup, dialog, row_frame) ##self.show_popup(account.account_name, str(account.account_balance))

# from PySide6.QtCore import QSize
# class AccountView(QFrame):
#     def sizeHint(self):
#         return QSize(600, 2100)

# from PySide6.QtCore import QSize
# class AccountCategoryView(QFrame):
#     def sizeHint(self):
#         return QSize(300, 300)