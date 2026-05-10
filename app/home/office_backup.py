#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0



from PySide6.QtWidgets import QVBoxLayout, QHBoxLayout, QStackedLayout, QFormLayout
from PySide6.QtWidgets import QWidget, QTableView, QFrame
from PySide6.QtWidgets import QLabel, QPushButton, QLineEdit, QTextEdit
from PySide6.QtWidgets import QSizePolicy, QGraphicsDropShadowEffect
from PySide6.QtWidgets import QDialog, QDialogButtonBox

from PySide6.QtCore import Qt, QRect, QEasingCurve
from PySide6.QtCore import  QPropertyAnimation
from PySide6.QtWidgets import QHeaderView
from PySide6.QtCore import QPointF, QPoint
from PySide6.QtGui import QColor, QPalette, QBrush, QRadialGradient, QFont

from functools import partial

from ..skyline import SkyLine # type: ignore
from ..gui.transaction_model import TransactionModel # type: ignore
from ..gui.accounts_view import AccountView
from..accounting.accounting2 import Accounting
from ..gui.components.slips import BalanceCard


class Office(QWidget):
    """
    The Office application page is for account and transaction management. This page
    is dedicated to transaction entry, account management, all report tasks and any 
    action related event can be done here.  

    Parameters
    ---------
        QWidget : Qt Widget object
            page frame

    Attributes
    ---------
        horizon expanded : bool
            signal for  expansion of the horizon frame, integrated logic
    """
    
    horizon_expanded = True # Track the state of the horizon panel for animation
    
    def __init__(self, system_records, data_manager, controller):
        
        '''System records constructo initialization

        Parameters
        --------- 
            system_records : class
                Main file manaagement class for shaared access

        Attributes
        ---------
            self.system_records  (instance) : System records class instance
            page_layout (QLayout) : Layout for the enttire page
            skyline (class instance) : Imported skyline class for custom widget 
            self.file_manager (class instance) : access to system_records.file_cabinet for file acces
            self.transaction_ledger (class instance) : access to the ledger class for transaction and account access
            self.scroll_canvass (QFrame) : Qt frame inhabits scroll area
            self.scroll_area (QScrollArea) : Qt Scrollable area enabbled for transacton display
        
        Public Methods 
        ------------
            create_row() :   create new rows for each transaction item
            toggle_header() :   toggle function for the horizon panel
            display_transactions() :   display available transaction data
        
        '''
        
        super().__init__()




        # >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
            #                 Iniitialize Data Stream and Connect to Skyline            #
        # <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<



        self.system_records = system_records   ## global system records instance

        self.data_stream = data_manager   ## connection to data manater for notifications and updates
        self.data_stream.active.connect(self.test_stream)
        
        skyline = SkyLine(self.data_stream)   ## Initialize and connect skyline to the data stream
        skyline.set_header_content()   ## fllls the header with loaded data


        self.system_records.archive_opened.connect(self.display_transactions) ## connect file opened signal to display transactions method
 
        self.accounting = Accounting(self.data_stream)
        

#       >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
        #                       Layout and Widget Configuration                             #
#       <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<


        
        page_layout = QVBoxLayout()    ## full page layout
        forecast_button_layout = QHBoxLayout()   ## layout for the forecast buttons in panel
        self.transaction_view = QTableView()     ## table view for transaction display
        self.transaction_view_layout = QHBoxLayout()   ## layout for the transaction view and labels
        self.page_options_layout = QVBoxLayout()   ## layout for ledger pages
        self.test_layout = QHBoxLayout()
        self.ledger_frame = QFrame()   # holds all content for styling
        self.table_of_contents_layout = QHBoxLayout()


        #>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>slip creation>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
        self.slip_frame = QFrame()
        self.slip_layout = QVBoxLayout()
        self.account_slip_entry = QLineEdit()
        self.amount_slip_entry = QLineEdit()
        self.account_slip_label = QLabel('Account')
        self.amount_slip_label = QLabel('Amount')
        self.slip_form = QFormLayout()
        self.account_slip_label.setStyleSheet("color: white;font-size: 22px ;font-family: Georgia;")
        self.amount_slip_label.setStyleSheet("color: white;font-size: 22px ;font-family: Georgia;")
        self.slip_form.addRow(self.account_slip_label, self.account_slip_entry)
        self.slip_form.addRow(self.amount_slip_label, self.amount_slip_entry)
        # self.slip.setMinimumHeight(400)
        self.amount_slip_entry.setMinimumWidth(60)
        self.account_slip_entry.setMinimumWidth(60)
        self.account_slip_entry.setMaximumWidth(150)
        self.amount_slip_entry.setMaximumWidth(150)
        self.slip_frame.setMaximumWidth(300)
        self.slip_frame.setMaximumHeight(500)
        self.slip_frame.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Maximum)
        self.slip_layout.addLayout(self.slip_form)
        self.slip_frame.setLayout(self.slip_layout)
        self.slip_frame.setObjectName('slip')
        self.slip_frame.setStyleSheet(""" QFrame#slip {border: 2px solid white;
                                      border-radius:20px;}""")
        
        self.update_button = QPushButton('Update Balance')
        self.update_button.setMaximumWidth(150)
        self.slip_layout.addWidget(self.update_button)
        self.slip_layout.addStretch()
        
        self.update_button.clicked.connect(self.get_new_balance)
        
        self.transaction_entry_frame = QFrame()
        self.transaction_entry_layout = QFormLayout(self.transaction_entry_frame)
        t_slip_layout = QVBoxLayout()
        
        # self.t_labels = {
        # 'self.t_type_label' : QLabel('Type:'),
        # 'self.t_date_label' : QLabel('Date:'),
        # 'self.t_amount_label' : QLabel('Amount:'),
        # 'self.t_account_label' : QLabel('Account:'),
        # 'self.t_desc_label' : QLabel('Description')
        # }
        self.t_labels = [QLabel('Type:'),
        QLabel('Date:'),
        QLabel('Amount:'),
        QLabel('Account:'),
        QLabel('Description')]
        # self.t_entries = {
        # 'self.t_type_entry' : QLineEdit(),
        # 'self.t_amount_entry' : QLineEdit(),
        # 'self.t_date_entry' : QLineEdit(),
        # 'self.t_account_entry' : QLineEdit(),
        # 'self.t_desc_entry' : QLineEdit()
        # }
        self.t_entries = [
        QLineEdit(),
        QLineEdit(),
        QLineEdit(),
        QLineEdit(),
        QLineEdit()]
        
        for i, (key, label)  in enumerate(zip(self.t_labels, self.t_entries)):
          
            self.transaction_entry_layout.addRow(key, label)
    
        
        # t_slip_layout.addWidget(self.transaction_entry_frame)
        self.slip_layout.addWidget(self.transaction_entry_frame)

        self.transaction_view_layout.setSpacing(5)
        self.drawer_layout = QVBoxLayout()
        drawer_stack = QStackedLayout()
        self.accounts_form = QFormLayout()
        self.full_page_widget = QFrame()
        
        self.full_page_layout = QHBoxLayout()
        self.full_page_widget.setLayout(self.full_page_layout)  ## widget for effect, holds evertying
        self.desktop_layout = QStackedLayout()

      
        forecast_button = QPushButton("forecast")   ## currently animates the drop down panel in skyview
        forecast_button_layout.addWidget(forecast_button)
        forecast_button.clicked.connect(skyline.toggle_header)

        self.drawer = Drawer('Accounts', self.data_stream.file_manager)
        self.account_drawer = Drawer('More Accounts', self.data_stream.file_manager)
        self.drawer.setParent(self.account_drawer)
        

        page_layout.addWidget(skyline)  
        page_layout.addLayout(self.table_of_contents_layout)
        self.setLayout(page_layout)

        
        


#       >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
        #                           Transaction View Setup                                     #
#       <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<


        
        self.transaction_ledger = self.data_stream.get_transactions()
        self.model = TransactionModel(self.transaction_ledger)
        self.transaction_view.setModel(self.model)
        self.transaction_view.setShowGrid(False)

        self.desktop_layout.addWidget(self.transaction_view)
        self.transaction_view_layout.addLayout(self.page_options_layout)
        self.transaction_view_layout.addLayout(self.desktop_layout)
        self.transaction_view_layout.addWidget(self.slip_frame)
        # 
        
        # self.transaction_view_layout.addLayout(self.drawer_layout)
        self.full_page_layout.addLayout(self.transaction_view_layout)
        page_layout.addWidget(self.full_page_widget)
        page_layout.addStretch(1)   ## fills space between header and display
        page_layout.addLayout(forecast_button_layout)  ## currently places at the botttom of the page




        self.system_records.archive_opened.connect(self.display_transactions) ## connect file opened signal to display transactions method
       


        
        self.transaction_view.setAlternatingRowColors(False)
    #     self.transaction_view.setStyleSheet("""
    #     QTableView {
    #         background: transparent;
    #         color: beige;
    #         font-size: 14pt;
    #     }
    # """)
        
        self.transaction_view.setStyleSheet(""" QTableView {
            background: transparent;       /* dark background */
            color: #ccc;                   /* soft gray text */
            gridline-color: #444;          /* horizontal line color */
            font-size: 18px;
                                            font-weight: bold;               /* slightly larger text */
            border: none;                  /* remove outer border */
        }""")
        #     table.setStyleSheet("""
        # QTableView {
        #     background: transparent;
        #     alternate-background-color: rgba(255, 255, 255, 30); /* optional row striping */
        #     gridline-color: rgba(255, 255, 255, 50);
        # }
        self.transaction_view.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
    #     self.transaction_view.setStyleSheet(""" QHeaderView::section {
    #         background: transparent; /* semi-transparent header */
    #         color: white; /* keep header text visible */
    #     }
    # """)

        self.transaction_display_button = QPushButton("Transactions")
        font = QFont()
        font.setFamily("Georgia")
        font.setPointSize(20)
        font.setBold(True)
        font.setItalic(True)
        self.transaction_display_button.setFont(font)
        self.transaction_display_button.setStyleSheet(""" QPushButton {border: 0xp;
                                                      background: transparent;
                                                      color: white;
                                                      padding-right:}""")
        
        self.account_display_button = QPushButton("Accounts")
 
        self.account_display_button.setFont(font)
        self.account_display_button.setStyleSheet(""" QPushButton {border: 0xp;
                                                      background: transparent;
                                                      color: white;
                                                  padding-right: 10px;}""")
        
        self.page_options_layout.setContentsMargins(5, 5, 5, 5)

        self.page_options_layout.addWidget(self.transaction_display_button)
  
        self.page_options_layout.addWidget(self.account_display_button)
        self.page_options_layout.addStretch()

        account_display = AccountView(self.data_stream)
        accounts_file = QFrame()

        accounts_file.setLayout(account_display.accounts_stack)

        self.desktop_layout.addWidget(accounts_file)

        
        # self.account_display_button = QPushButton('View Accounts')
        # self.account_display_button.setMinimumWidth(250)

        # self.drawer_layout.addWidget(self.account_display_button)
        # self.drawer_layout.setContentsMargins(15, 10, 15, 10)

        self.account_display_button.clicked.connect(
            lambda: self.desktop_layout.setCurrentIndex(1)
        )

        # self.transaction_view_button = QPushButton('View Transactions')
        # self.transaction_view_button.setMinimumWidth(250)
        # self.drawer_layout.addWidget(self.transaction_view_button)
        self.transaction_display_button.clicked.connect(
            lambda: self.desktop_layout.setCurrentIndex(0)
        )
    
        # print("Table minimum:", self.transaction_view.minimumSizeHint())

        self.transaction_view.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Expanding)
        self.content_buttons = {

        'asset_content_button' : QPushButton("Assets"),
        'liability_content_button' : QPushButton('Liabilities'),
        'equity_content_button' : QPushButton('Equity'),
        'incomes_content_button' : QPushButton('Income'),
        'expense_content_button' : QPushButton('Expense')  
        }

        for key, button in self.content_buttons.items():
            button.setStyleSheet(""" QPushButton {border: 0xp;
                                                      background-color: #0f0f0f;
                                                      color: white;
                                                  padding-right: 10px;}""")
            font = QFont()
            font.setFamily("Georgia")
            font.setPointSize(18)
            font.setBold(True)
            font.setItalic(True)
            button.setFont(font)

            self.table_of_contents_layout.addWidget(button)

        self.content_buttons['asset_content_button'].clicked.connect(lambda : account_display.accounts_stack.setCurrentIndex(0))
        self.content_buttons['liability_content_button'].clicked.connect( lambda : account_display.accounts_stack.setCurrentIndex(2))
        # <<<<<<<<<<<<<<<<<<<<<<< Methods for Transaction Library >>>>>>>>>>>>>>>>>>>>>>>>>>

        
         
        center = QPointF(self.full_page_widget.width()/2, self.full_page_widget.height()/2)
        radius = max(self.full_page_widget.width(), self.full_page_widget.height())
        palette = QPalette()
        gradient = QRadialGradient(center, radius)
        gradient.setColorAt(0, QColor(255, 255, 200, 80))  # warm glow
        gradient.setColorAt(1, QColor(0, 0, 0, 0))         # fade to transparent
        palette.setBrush(QPalette.Window, QBrush(gradient))
        self.full_page_widget.setAutoFillBackground(True)
        self.full_page_widget.setPalette(palette)

        

        
    def get_new_balance(self):
        account = self.account_to_update = self.account_slip_entry.text()
        amount = self.new_balance = self.amount_slip_entry.text()
        self.accounting.update_balances(account, float(amount))
        self.data_stream.file_manager.file_cabinet.save_accounts()
    
    def check_test(self, test = bool):
        if test:
            print("You have connected to the signal.....")

    def create_row(self, text):
        """
        Creates a single row widget with the given text.
        """
        row_widget = QFrame()
        row_widget.setFrameShape(QFrame.StyledPanel)
        row_layout = QVBoxLayout(row_widget)

        # Add a label to the row
        label = QLabel(text)
        label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        row_layout.addWidget(label)

        return row_widget
    
    def test_stream(self, active : bool):
        if active:
            print("Test data stream function")
        else: 
            print("Data stream inactive")




    def display_transactions(self, is_open):
        '''
        dispaly all transactions int he scroll frame. Creates row widgets
        that hold the test for display in the scroll area
        Also sets style sheet for dispayed rows.  

        Parametes
        --------
        is_open (signal) :  Qt signal for referencing loaded files

        Returns
        ------
        None
        '''
        if is_open:
            self.model.transactions = self.transaction_ledger
            self.model.layoutChanged.emit()
    #         for item in self.transaction_ledger:
        
    #             row = self.create_row(f" {item}")
    #             row.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
    #             self.container_layout.addWidget(row)
            
    #         self.container_widget.setStyleSheet("""
    #     QFrame {
    #         background-color: #0f0f0f;
    #         border-radius: 6px;
    #                                     border: 1px solid #1f1f1f;
    #         margin: 5px;
    #         padding: 10px;
    #     }
    #     QLabel {
    #         font-size: 20px;
    #         color: #ffffff;
    #     }
    # """)
# class Drawer(QWidget):
#     def __init__(self, title, files):
#         super().__init__()
#         self.button = QPushButton(title)
#         self.content = QFrame()
#         self.content.setMaximumHeight(0)  # collapsed
#         self.file_manager = files
#         self.anim = QPropertyAnimation(self.content, b"maximumHeight")
#         self.anim.setDuration(300)

#         self.button.clicked.connect(self.toggle)

#         layout = QVBoxLayout(self)
#         layout.addWidget(self.button)
#         layout.addWidget(self.content, stretch=1)
#         self.fill_drawer()
#     def open_drawer(self):
#         pass

#     def fill_drawer(self):

#         account_layout = QFormLayout()
    
#         for account in self.file_manager.file_cabinet.accounts_folder['accounts']:
#             label = QLabel(account.account_name)
#             label.setStyleSheet(""" QLabel {
#                                 font-size: 18px;
#                                 color: white;
#                                 }""")
            
#             amount = QLabel(str(account.account_balance))
#             amount.setStyleSheet(""" QLabel {
#                                 font-size: 18px;
#                                 color: white;
#                                 }""")


#             account_layout.addRow(label, amount)
#         self.content.setLayout(account_layout)
 

#     def toggle(self):
#         if self.content.maximumHeight() == 0:
#             self.anim.setStartValue(0)
#             self.anim.setEndValue(200)  # expanded height
#         else:
#             self.anim.setStartValue(self.content.maximumHeight())
#             self.anim.setEndValue(0)
#         self.anim.start()


class Drawer(QWidget):
    def __init__(self, title, files):
        super().__init__()
        self.button = QPushButton(title)
        self.content = QFrame()
        self.content.setMaximumHeight(0)  # collapsed
        self.file_manager = files
        self.anim = QPropertyAnimation(self.content, b"maximumHeight")
        self.anim.setDuration(300)

        self.button.clicked.connect(self.toggle)

        layout = QVBoxLayout(self)
        layout.addWidget(self.button)
        layout.addWidget(self.content, stretch=1)
        # layout.addStretch()
        self.fill_drawer()

    def fill_drawer(self):
        account_layout = QFormLayout()
        for account in self.file_manager.file_cabinet.accounts_folder['accounts']:
            label = QLabel(account.account_name)
            label.setStyleSheet("font-size: 18px; color: white;")
            amount = QLabel(str(account.account_balance))
            amount.setStyleSheet("font-size: 18px; color: white;")
            account_layout.addRow(label, amount)
        self.content.setLayout(account_layout)

    def toggle(self):
        if self.content.maximumHeight() == 0:
            self.anim.setStartValue(0)
            self.anim.setEndValue(self.content.sizeHint().height())
        else:
            self.anim.setStartValue(self.content.maximumHeight())
            self.anim.setEndValue(0)
        self.anim.start()


# class AccountView(QWidget):
#     def __init__(self, files):
#         super().__init__()


#         self.data_stream = files

#         self.all_accounts_frame = QFrame()
#         self.account_view_layout = QHBoxLayout(self.all_accounts_frame)
#         self.top_tier_layout = QHBoxLayout()
#         self.bottom_tier_layout =QHBoxLayout()
#         self.accounts_stack = QStackedLayout(self.all_accounts_frame)
#         # Data frames
#         self.asset_account_frame = QFrame()
#         self.liability_account_frame = QFrame()
#         self.equity_account_frame = QFrame()
#         self.income_account_frame = QFrame()
#         self.expense_account_frame = QFrame()

#         self.asset_account_form = QFormLayout(self.asset_account_frame)
#         self.liability_account_form = QFormLayout(self.liability_account_frame)
#         self.equity_account_form = QFormLayout(self.equity_account_frame)
#         self.income_account_form = QFormLayout(self.income_account_frame)
#         self.expense_account_form = QFormLayout(self.expense_account_frame)
#         self.account_view_layout.setSpacing(5) 
#         # self.asset_account_form.setFieldGrowthPolicy(QFormLayout.FieldsStayAtSizeHint)
#         # self.all_accounts_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Maximum)
#         # self.asset_account_frame.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Preferred)
#         # # self.asset_account_frame.setMaximumWidth(500)
#         # self.liability_account_frame.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        
#         # self.equity_account_frame.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        
#         # self.income_account_frame .setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        
#         # self.expense_account_frame.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
#         self.assets_accounts= []
#         self.liability_accounts = []
#         self.equity_accounts = []
#         self.income_accounts = []
#         self.expense_accounts = []

        

#         self.fill_accounts()
        
#         self.accounts_ledger = [self.assets_accounts, self.liability_accounts, 
#                                 self.equity_accounts, self.income_accounts, self.expense_accounts]
        
#         self.all_forms = [self.asset_account_form, self.liability_account_form, self.equity_account_form, 
#                           self.income_account_form, self.expense_account_form]
        
#         for i, (account, form) in enumerate(zip(self.accounts_ledger, self.all_forms), start = 0):
#             self.set_account_labels(account, form)




#         self.asset_account_frame.setObjectName('asset_frame')
#         # self.asset_account_frame.setStyleSheet("QFrame#asset_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none; background-color: #9F8C76;}")
#         self.asset_account_frame.setStyleSheet("QFrame#asset_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none; }")
# #         self.asset_account_frame.setStyleSheet("""
# #     QFrame#asset_frame {
# #     background-color: #f5f0e6;   /* parchment beige */
# #     border: 2px solid #5a4632;   /* leather brown */
# #     border-radius: 6px;
# # }
                                            
# # """)


#         self.liability_account_frame.setObjectName('liability_frame')
#         self.liability_account_frame.setStyleSheet("QFrame#liability_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")

#         self.equity_account_frame.setObjectName('equity_frame')
#         self.equity_account_frame.setStyleSheet("QFrame#equity_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")

#         self.income_account_frame.setObjectName('income_frame')
#         self.income_account_frame.setStyleSheet("QFrame#income_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")

#         self.expense_account_frame.setObjectName('expense_frame')
#         self.expense_account_frame.setStyleSheet("QFrame#expense_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")

        



        

#         # Assemble row (give data frames stretch so entry columns keep their width)
#         self.accounts_stack.addWidget(self.asset_account_frame)
#         self.accounts_stack.addWidget(self.liability_account_frame)
#         self.accounts_stack.addWidget(self.equity_account_frame)
#         self.accounts_stack.addWidget(self.income_account_frame)
#         self.accounts_stack.addWidget(self.expense_account_frame)

#         self.account_view_layout.setSpacing(25) 


#         self.asset_account_form.setHorizontalSpacing(25)
#         self.liability_account_form.setHorizontalSpacing(25)
#         self.equity_account_form.setHorizontalSpacing(25)
#         self.income_account_form.setHorizontalSpacing(25)
#         self.expense_account_form.setHorizontalSpacing(25)

#         self.asset_account_form.setVerticalSpacing(15)
#         self.liability_account_form.setVerticalSpacing(15)
#         self.equity_account_form.setVerticalSpacing(15)
#         self.income_account_form.setVerticalSpacing(15)
#         self.expense_account_form.setVerticalSpacing(15)

#         self.asset_account_form.setContentsMargins(10, 10, 10, 10)
#         self.liability_account_form.setContentsMargins(10, 10, 10, 10)
#         self.equity_account_form.setContentsMargins(10, 10, 10, 10)
#         self.income_account_form.setContentsMargins(10, 10, 10, 10)
#         self.expense_account_form.setContentsMargins(10, 10, 10, 10)

#         print("Form minimum:", self.asset_account_form.minimumSize())

#     def fill_accounts(self):
#         # Split accounts
#         accounts = self.data_stream.file_manager.file_cabinet.accounts_folder['accounts']

#         for account in accounts:
#             if account.account_type == 'asset':
#                 self.assets_accounts.append(account)
#             elif account.account_type == 'liability':
#                 self.liability_accounts.append(account)
#             elif account.account_type == 'equity':
#                 self.equity_accounts.append(account)
#             elif account.account_type == 'income':
#                 self.income_accounts.append(account)
#             elif account.account_type == 'expense':
#                 self.expense_accounts.append(account)


#     def show_popup(self, name, amount):
#         dialog = BalanceCard(name, amount)
#         return dialog



#     def set_account_labels(self, accounts_list, form):
#         for account in accounts_list:
#             row_frame = QFrame()
#             layout = QHBoxLayout(self)
            
#             label = QLabel(account.account_name)
#             label.setStyleSheet( "font-family: 'Georgia'; font-size: 24px; font-weight: bold; color: #4682b4"  
# )           
# #             label.setStyleSheet( "font-family: 'Georgia'; font-size: 24px; font-weight: bold; color: black"  
# # )
      
# #             label.setStyleSheet( "font-family: 'Georgia'; font-size: 22px; color: #FFFFF0"  
# # )
      
#             # shadow = QGraphicsDropShadowEffect()
#             # shadow.setBlurRadius(4)       # soft halo
#             # shadow.setOffset(0, 0)        # centered
#             # shadow.setColor(QColor("#000000"))
#             # label.setGraphicsEffect(shadow)

#             # label.setFixedWidth(150)
#             amount = QLabel("$" + str(account.account_balance))
#             # amount = QPushButton(amount_string)
#             amount.setAlignment(Qt.AlignRight)
#             # amount.setFixedWidth(150)
#             amount.setStyleSheet("font-size: 20px; color: gold;")
#             layout.addWidget(label)
#             layout.addStretch()
#             layout.addWidget(amount)
#             row_frame.setLayout(layout)
#             def make_handler(acc=account, row = row_frame):
#                 def handler(event):
#                     print(f"Slip opened for {acc.account_name}")
#                 # here you can call self.openSlip(acc) or similar
#                     # pop_up = partial(self.show_popup(str(account.account_name), str(account.account_balance) ) )
#                     pop_up = partial(self.show_popup, acc.account_name, str(acc.account_balance))
#                     popup = self.show_popup(acc.account_name, str(acc.account_balance))
#                     global_pos = row.mapToGlobal(QPoint(0, row.height()))
#                     popup.move(global_pos)
#                     popup.show()
#                     global_pos = row.mapToGlobal(QPoint(0, row.height()))
#                     pop_up.move(global_pos + QPoint(2, row.height() + 100))
                   
#                 return handler
#             row_frame.mousePressEvent = make_handler(account, row_frame)
#             form.addRow(row_frame)
            
            

#     def add_entry_fields(self):
#         print(f"the range of the accounts is {range(len(self.assets_liabilities))}")
#         for _ in range(len(self.assets_liabilities)):
#             entry = QLineEdit()
#             entry.setStyleSheet("QLineEdit { background: #222; color: white; border: 1px solid #888; padding: 4px; }")
#             # entry.setFixedWidth(200)
#             # entry.setFixedHeight(30)
#             entry.setMinimumWidth(200)
     
#             self.asset_liability_entry_layout.addWidget(entry)
#             # entry.setStyleSheet("QLineEdit { background: #222; color: white; border: 1px solid #888; padding: 4px; }")

#         for _ in range(len(self.incomes_expenses)):
#             entry = QLineEdit()
#             entry.setStyleSheet("QLineEdit { background: #222; color: white; border: 1px solid #888; padding: 4px; }")

#             # entry.setFixedWidth(200)
#             # entry.setFixedHeight(30)
#             self.balance_sheet_entry_layout.addWidget(entry)
            

        
# class BalanceCard(QDialog):
#     def __init__(self, account : str, amount : str, parent = None):
#         super().__init__(parent)
#         self.setWindowTitle("Update Balance")
#         self.setModal(True) 
#         self.setGeometry(0, 0, 800, 200)
#         self.account_name = account
#         self.account_balance = amount

#         self.card_frame = QFrame()
#         self.card_frame.setObjectName('card_frame')
#         self.card_frame.setStyleSheet( """ QFrame#card_frame { border-bottom: 2px solid black;}""")
#         self.card_layout = QHBoxLayout()
#         self.card_frame.setLayout(self.card_layout)
#         self.account_label = QLabel(self.account_name) if self.account_name else QLabel(' ')
#         self.balance_entry = QLineEdit()
#         self.balance_entry.setPlaceholderText(self.account_balance) if self.account_balance else self.balance_entry.setPlaceholderText('0')
#         self.dialogue_layout = QVBoxLayout()

#         self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
#         self.button_box.accepted.connect(self.accept)  # OK clicked
#         self.button_box.rejected.connect(self.reject)  # Cancel clicked)

#         self.card_layout.addWidget(self.account_label)
#         # self.card_layout.addStretch()
#         self.card_layout.addWidget(self.balance_entry)
#         self.dialogue_layout.addWidget(self.card_frame)
#         self.dialogue_layout.addWidget(self.button_box)
#         self.setLayout(self.dialogue_layout)



# class RowWidget(QFrame):
#     def __init__(self, label_text, amount_text, parent=None):
#         super().__init__(parent)
#         self.setStyleSheet("background: transparent; border: none;")
#         layout = QHBoxLayout(self)
#         label = QLabel(label_text)
#         label.setStyleSheet("color: #4682b4; font: bold 24px;")
#         amount = QLabel(amount_text)
#         amount.setStyleSheet("color: white; font: 24px;")
#         layout.addWidget(label)
#         layout.addStretch()
#         layout.addWidget(amount)
# class InputDialog(QDialog):
#     def __init__(self, parent=None):
#         super().__init__(parent)
#         self.setWindowTitle("Enter Your Name")
#         self.setModal(True)  # Makes it block interaction with the main window

#         # Widgets
#         self.label = QLabel("Please enter your name:")
#         self.input_field = QLineEdit()
#         self.input_field.setPlaceholderText("Type here...")

#         # OK / Cancel buttons
#         self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
#         self.button_box.accepted.connect(self.accept)  # OK clicked
#         self.button_box.rejected.connect(self.reject)  # Cancel clicked

#         # Layout
#         layout = QVBoxLayout()
#         layout.addWidget(self.label)
#         layout.addWidget(self.input_field)
#         layout.addWidget(self.button_box)
#         self.setLayout(layout)

#     def get_input(self):
#         """Return the text entered by the user."""
#         return self.input_field.text().strip()


# # Main application window
# class MainWindow(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("PySide6 Pop-up Example")
#         self.resize(300, 150)

#         # Button to trigger pop-up
#         self.button = QPushButton("Open Pop-up")
#         self.button.clicked.connect(self.show_popup)

#         layout = QVBoxLayout()
#         layout.addWidget(self.button)
#         self.setLayout(layout)

#     def show_popup(self):
#         dialog = InputDialog(self)
#         if dialog.exec() == QDialog.Accepted:
#             name = dialog.get_input()
#             if name:
#                 QMessageBox.information(self, "Hello", f"Hello, {name}!")
#             else:
#                 QMessageBox.warning(self, "Warning", "You didn't enter a name.")




# class AccountView(QWidget):
#     def __init__(self, files):
#         super().__init__()
#         self.data_stream = files

#         self.accounts_stack = QStackedLayout(self)
#         self.categories = {
#             "asset": AccountCategoryView("asset"),
#             "liability": AccountCategoryView("liability"),
#             "equity": AccountCategoryView("equity"),
#             "income": AccountCategoryView("income"),
#             "expense": AccountCategoryView("expense"),
#         }

#         for view in self.categories.values():
#             self.accounts_stack.addWidget(view)

#         self.fill_accounts()

#     def fill_accounts(self):
#         accounts = self.data_stream.file_manager.file_cabinet.accounts_folder['accounts']
#         for account in accounts:
#             if account.account_type in self.categories:
#                 self.categories[account.account_type].add_account(account)



# class AccountCategoryView(QFrame):
#     def __init__(self, category_name):
#         super().__init__()
#         self.setObjectName(f"{category_name}_frame")
#         self.form = QFormLayout(self)
#         self.form.setHorizontalSpacing(25)
#         self.form.setVerticalSpacing(15)
#         self.form.setContentsMargins(10, 10, 10, 10)

#     def add_account(self, account):
#         row_frame = QFrame()
#         layout = QHBoxLayout(row_frame)

#         label = QLabel(account.account_name)
#         label.setStyleSheet("font-family: 'Georgia'; font-size: 24px; font-weight: bold; color: #4682b4")
#         amount = QLabel(f"${account.account_balance}")
#         amount.setAlignment(Qt.AlignRight)
#         amount.setStyleSheet("font-size: 20px; color: gold;")

#         layout.addWidget(label)
#         layout.addStretch()
#         layout.addWidget(amount)

#         row_frame.mousePressEvent = lambda event: BalanceCard(account.account_name, account.account_balance).show()
#         self.form.addRow(row_frame)



#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# """
# Office Module - Financial Development Application
# Author: Zharon Drechesel
# Date: 2023-10-01
# Version: 1.0.0

# The Office application page handles account and transaction management,
# including transaction entry, account management, and reporting tasks.
# """

# # ============================================================================
# # IMPORTS
# # ============================================================================

# # PySide6 Widgets
# from PySide6.QtWidgets import (
#     QVBoxLayout, QHBoxLayout, QStackedLayout, QFormLayout,
#     QWidget, QTableView, QFrame, QLabel, QPushButton, QLineEdit,
#     QSizePolicy, QDialog, QDialogButtonBox, QHeaderView
# )

# # PySide6 Core
# from PySide6.QtCore import Qt, QPropertyAnimation, QPoint

# # PySide6 GUI
# from PySide6.QtGui import QColor, QPalette, QBrush, QRadialGradient, QFont

# # Internal imports
# from ..skyline import SkyLine
# from ..gui.transaction_model import TransactionModel
# from ..gui.accounts_view import AccountView
# from ..accounting.accounting2 import Accounting


# # ============================================================================
# # MAIN OFFICE CLASS
# # ============================================================================

# class Office(QWidget):
#     """
#     The Office application page for account and transaction management.
    
#     This page is dedicated to transaction entry, account management, 
#     all report tasks and any action-related events.

#     Attributes
#     ----------
#     horizon_expanded : bool
#         Signal for expansion of the horizon frame, integrated logic
#     """
    
#     horizon_expanded = True
    
#     def __init__(self, system_records, data_manager, controller):
#         """
#         Initialize the Office page.

#         Parameters
#         ----------
#         system_records : class
#             Main file management class for shared access
#         data_manager : class
#             Connection to data manager for notifications and updates
#         controller : class
#             Application controller
#         """

#         super().__init__()
        
#         # ===================================================================
#         #                       INITIALIZE DATA STREAMS
#         # ===================================================================


#         self.system_records = system_records
#         self.data_stream = data_manager
#         self.accounting = Accounting(self.data_stream)
#         self.transaction_ledger = self.data_stream.get_transactions()
        
#         # Connect signals
#         self.data_stream.active.connect(self.test_stream)
#         self.system_records.archive_opened.connect(self.display_transactions)
        
#         # ===================================================================
#         #                   INITIALIZE SKYLINE HEADER
#         # ===================================================================
        
#         skyline = SkyLine(self.data_stream)
#         skyline.set_header_content()
        
#         # ====================================================================
#         #                           CREATE LAYOUTS
#         # ====================================================================
        
#         page_layout = QVBoxLayout()
#         self.transaction_view_layout = QHBoxLayout()
#         self.page_options_layout = QVBoxLayout()
#         self.table_of_contents_layout = QHBoxLayout()
#         self.desktop_layout = QStackedLayout()
        
#         # ====================================================================
#         #                           CREATE WIDGETS
#         # ====================================================================
        
#         self._create_transaction_view()
#         self._create_slip_frame()
#         self._create_account_view()
#         self._create_navigation_buttons()
#         self._create_content_buttons()
        
#         # ====================================================================
#         #               CREATE FULL PAGE WIDGET WITH GRADIENT
#         # ====================================================================
        
#         self.full_page_widget = QFrame()
#         self.full_page_layout = QHBoxLayout()
#         self.full_page_widget.setLayout(self.full_page_layout)
#         self._apply_gradient_background()
        
#         # ====================================================================
#         # ASSEMBLE LAYOUTS
#         # ====================================================================
        
#         # Assemble transaction view area
#         self.transaction_view_layout.addLayout(self.page_options_layout)
#         self.transaction_view_layout.addLayout(self.desktop_layout)
#         self.transaction_view_layout.addWidget(self.slip_frame)
#         self.transaction_view_layout.setSpacing(5)
        
#         # Assemble full page
#         self.full_page_layout.addLayout(self.transaction_view_layout)
        
#         # Assemble main page layout
#         page_layout.addWidget(skyline)
#         page_layout.addLayout(self.table_of_contents_layout)
#         page_layout.addWidget(self.full_page_widget)
#         page_layout.addStretch(1)
        
#         # Add forecast button
#         forecast_button_layout = QHBoxLayout()
#         forecast_button = QPushButton("forecast")
#         forecast_button.clicked.connect(skyline.toggle_header)
#         forecast_button_layout.addWidget(forecast_button)
#         page_layout.addLayout(forecast_button_layout)
        
#         self.setLayout(page_layout)
    
#     # ========================================================================
#     # WIDGET CREATION METHODS
#     # ========================================================================
    
#     def _create_transaction_view(self):
#         """Create and configure the transaction table view."""
#         self.transaction_view = QTableView()
#         self.model = TransactionModel(self.transaction_ledger)
#         self.transaction_view.setModel(self.model)
        
#         # Configure appearance
#         self.transaction_view.setAlternatingRowColors(False)
#         self.transaction_view.setStyleSheet("""
#             QTableView {
#                 background: transparent;
#                 color: beige;
#                 font-size: 14pt;
#             }
#         """)
#         self.transaction_view.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
#         self.transaction_view.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Expanding)
        
#         # Add to desktop layout
#         self.desktop_layout.addWidget(self.transaction_view)
    
#     def _create_slip_frame(self):
#         """Create the transaction slip entry frame."""
#         self.slip_frame = QFrame()
#         self.slip_layout = QVBoxLayout()
#         self.slip_form = QFormLayout()
        
#         # Create form fields
#         self.account_slip_label = QLabel('Account')
#         self.amount_slip_label = QLabel('Amount')
#         self.account_slip_entry = QLineEdit()
#         self.amount_slip_entry = QLineEdit()
        
#         # Style labels
#         label_style = "color: white; font-size: 22px; font-family: Georgia;"
#         self.account_slip_label.setStyleSheet(label_style)
#         self.amount_slip_label.setStyleSheet(label_style)
        
#         # Add to form
#         self.slip_form.addRow(self.account_slip_label, self.account_slip_entry)
#         self.slip_form.addRow(self.amount_slip_label, self.amount_slip_entry)
        
#         # Configure sizing
#         self.amount_slip_entry.setMinimumWidth(60)
#         self.account_slip_entry.setMinimumWidth(60)
#         self.account_slip_entry.setMaximumWidth(100)
#         self.amount_slip_entry.setMaximumWidth(100)
#         self.slip_frame.setMaximumWidth(300)
#         self.slip_frame.setMaximumHeight(500)
#         self.slip_frame.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Maximum)
        
#         # Style frame
#         self.slip_frame.setObjectName('slip')
#         self.slip_frame.setStyleSheet("""
#             QFrame#slip {
#                 border: 2px solid white;
#                 border-radius: 20px;
#             }
#         """)
        
#         # Assemble
#         self.slip_layout.addLayout(self.slip_form)
#         self.slip_frame.setLayout(self.slip_layout)
    
#     def _create_account_view(self):
#         """Create the account view and add to desktop layout."""
#         account_display = AccountView(self.data_stream)
#         accounts_file = QFrame()
#         accounts_file.setLayout(account_display.accounts_stack)
#         self.desktop_layout.addWidget(accounts_file)
    
#     def _create_navigation_buttons(self):
#         """Create navigation buttons for switching between views."""
#         # Create font for buttons
#         font = QFont()
#         font.setFamily("Georgia")
#         font.setPointSize(20)
#         font.setBold(True)
#         font.setItalic(True)
        
#         button_style = """
#             QPushButton {
#                 border: 0px;
#                 background: transparent;
#                 color: white;
#                 padding-right: 10px;
#             }
#         """
        
#         # Transaction display button
#         self.transaction_display_button = QPushButton("Transactions")
#         self.transaction_display_button.setFont(font)
#         self.transaction_display_button.setStyleSheet(button_style)
#         self.transaction_display_button.clicked.connect(
#             lambda: self.desktop_layout.setCurrentIndex(0)
#         )
        
#         # Account display button
#         self.account_display_button = QPushButton("Accounts")
#         self.account_display_button.setFont(font)
#         self.account_display_button.setStyleSheet(button_style)
#         self.account_display_button.clicked.connect(
#             lambda: self.desktop_layout.setCurrentIndex(1)
#         )
        
#         # Add to layout
#         self.page_options_layout.setContentsMargins(5, 5, 5, 5)
#         self.page_options_layout.addWidget(self.transaction_display_button)
#         self.page_options_layout.addWidget(self.account_display_button)
#         self.page_options_layout.addStretch()
    
#     def _create_content_buttons(self):
#         """Create table of contents buttons for account categories."""
#         # Create font
#         font = QFont()
#         font.setFamily("Georgia")
#         font.setPointSize(18)
#         font.setBold(True)
#         font.setItalic(True)
        
#         button_style = """
#             QPushButton {
#                 border: 0px;
#                 background-color: #0f0f0f;
#                 color: white;
#                 padding-right: 10px;
#             }
#         """
        
#         # Create buttons dictionary
#         self.content_buttons = {
#             'asset_content_button': QPushButton("Assets"),
#             'liability_content_button': QPushButton('Liabilities'),
#             'equity_content_button': QPushButton('Equity'),
#             'incomes_content_button': QPushButton('Income'),
#             'expense_content_button': QPushButton('Expense')
#         }
        
#         # Style and add buttons
#         for button in self.content_buttons.values():
#             button.setStyleSheet(button_style)
#             button.setFont(font)
#             self.table_of_contents_layout.addWidget(button)
        
#         # Connect signals (placeholder - requires account_display reference)
#         # self.content_buttons['asset_content_button'].clicked.connect(
#         #     lambda: account_display.accounts_stack.setCurrentIndex(0)
#         # )
#         # self.content_buttons['liability_content_button'].clicked.connect(
#         #     lambda: account_display.accounts_stack.setCurrentIndex(2)
#         # )
    
#     def _apply_gradient_background(self):
#         """Apply radial gradient background to the full page widget."""
#         center = QPoint(self.full_page_widget.width() / 2, 
#                         self.full_page_widget.height() / 2)
#         radius = max(self.full_page_widget.width(), self.full_page_widget.height())
        
#         gradient = QRadialGradient(center, radius)
#         gradient.setColorAt(0, QColor(255, 255, 200, 80))  # warm glow
#         gradient.setColorAt(1, QColor(0, 0, 0, 0))  # fade to transparent
        
#         palette = QPalette()
#         palette.setBrush(QPalette.Window, QBrush(gradient))
#         self.full_page_widget.setAutoFillBackground(True)
#         self.full_page_widget.setPalette(palette)
    
#     # ========================================================================
#     # PUBLIC METHODS
#     # ========================================================================
    
#     def display_transactions(self, is_open):
#         """
#         Display all transactions in the table view.

#         Parameters
#         ----------
#         is_open : bool
#             Signal indicating if file is loaded
#         """
#         if is_open:
#             self.model.transactions = self.transaction_ledger
#             self.model.layoutChanged.emit()
    
#     def test_stream(self, active: bool):
#         """
#         Test data stream connection.

#         Parameters
#         ----------
#         active : bool
#             Whether the data stream is active
#         """
#         if active:
#             print("Test data stream function")
#         else:
#             print("Data stream inactive")
    
#     def check_test(self, test: bool):
#         """Test signal connection."""
#         if test:
#             print("You have connected to the signal.....")
    
#     def create_row(self, text):
#         """
#         Create a single row widget with the given text.
        
#         Parameters
#         ----------
#         text : str
#             Text to display in the row
            
#         Returns
#         -------
#         QFrame
#             The created row widget
#         """
#         row_widget = QFrame()
#         row_widget.setFrameShape(QFrame.StyledPanel)
#         row_layout = QVBoxLayout(row_widget)
        
#         label = QLabel(text)
#         label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
#         row_layout.addWidget(label)
        
#         return row_widget


# # ============================================================================
# # DRAWER CLASS
# # ============================================================================

# class Drawer(QWidget):
#     """
#     Collapsible drawer widget for displaying account information.
    
#     Parameters
#     ----------
#     title : str
#         Title displayed on the drawer button
#     files : object
#         File manager instance containing account data
#     """
    
#     def __init__(self, title, files):
#         super().__init__()
        
#         self.button = QPushButton(title)
#         self.content = QFrame()
#         self.content.setMaximumHeight(0)  # Start collapsed
#         self.file_manager = files
        
#         # Setup animation
#         self.anim = QPropertyAnimation(self.content, b"maximumHeight")
#         self.anim.setDuration(300)
        
#         # Connect button
#         self.button.clicked.connect(self.toggle)
        
#         # Setup layout
#         layout = QVBoxLayout(self)
#         layout.addWidget(self.button)
#         layout.addWidget(self.content, stretch=1)
        
#         self.fill_drawer()
    
#     def fill_drawer(self):
#         """Populate the drawer with account information."""
#         account_layout = QFormLayout()
        
#         for account in self.file_manager.file_cabinet.accounts_folder['accounts']:
#             label = QLabel(account.account_name)
#             label.setStyleSheet("font-size: 18px; color: white;")
            
#             amount = QLabel(str(account.account_balance))
#             amount.setStyleSheet("font-size: 18px; color: white;")
            
#             account_layout.addRow(label, amount)
        
#         self.content.setLayout(account_layout)
    
#     def toggle(self):
#         """Toggle the drawer open/closed with animation."""
#         if self.content.maximumHeight() == 0:
#             # Open
#             self.anim.setStartValue(0)
#             self.anim.setEndValue(self.content.sizeHint().height())
#         else:
#             # Close
#             self.anim.setStartValue(self.content.maximumHeight())
#             self.anim.setEndValue(0)
        
#         self.anim.start()