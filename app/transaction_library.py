#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0




from PySide6.QtWidgets import QVBoxLayout, QWidget, QPushButton, QLabel,  QFrame, QLineEdit
from PySide6.QtWidgets import QHBoxLayout, QScrollArea, QTableView, QStackedLayout, QStackedWidget
from PySide6.QtWidgets import QSizePolicy, QFormLayout, QGraphicsDropShadowEffect
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QMessageBox
from PySide6.QtCore import Qt, QRect, QEasingCurve
from PySide6.QtCore import  QPropertyAnimation
from PySide6.QtWidgets import QHeaderView
from PySide6.QtCore import Signal, QPointF, QPoint
from PySide6.QtGui import QColor, QPalette, QBrush, QRadialGradient

from functools import partial

from .skyline import SkyLine # type: ignore
from gui.transaction_model import TransactionModel # type: ignore

class TransactionLibrary(QWidget):
    """
    Transaction Library page is handles all transaction objects. Primary transactiopn enty, display
    queries, and updates are handled in the Transaction Library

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
    
    def __init__(self, system_records, ledger, data_manager, controller):
        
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



            # <<<<<<<<<<<<<<<<<<< Intialize File Access and Data Stream >>>>>>>>>>>>>>>>>>

        self.system_records = system_records # shared system records instance
        self.file_manager = ledger # access to all files in the file cabinet
        self.data_stream = data_manager ## connection to data manater for notifications and updates
        self.data_stream.active.connect(self.test_stream)
        
        skyline = SkyLine(self.data_stream) # skyline custom widget header for labels, notificatons, and buttons
        skyline.set_header_content()

        
 

            # <<<<<<<<<<<<<<<<<<< Layout and Widget Configuration >>>>>>>>>>>>>>>>>>
        
        page_layout = QVBoxLayout()
        forecast_button_layout = QHBoxLayout()   ## layout for the forecast buttons in panel
        self.transaction_view = QTableView()     ## table view for transaction display
        self.transaction_view_layout = QHBoxLayout() ## layout for the transaction view and labels
        test_widget = QWidget()     ## test widget for debugging layout
        forecast_button = QPushButton("forecast")
        self.drawer_layout = QVBoxLayout()
        drawer_stack = QStackedLayout()
        self.accounts_form = QFormLayout()
        self.desktop_layout = QStackedLayout()
        # self.desktop = QFrame()
        self.drawer = Drawer('Accounts', self.file_manager)
        self.account_drawer = Drawer('More Accounts', self.file_manager)
        self.drawer.setParent(self.account_drawer)
        
        self.horizon_frame = skyline.horizon_frame # hidale notificaion panel in skyline


        page_layout.addWidget(skyline)
        self.setLayout(page_layout)
        # page_layout.stretch(0)
        text = "Transaction Library Page - Manage all transactions here."
        label = QLabel(text)
        label.setAlignment(Qt.AlignCenter)
        
        


  
        forecast_button_layout.addWidget(forecast_button)


                ## <<<<<<<<<<<<<<<<<< Transaction View Setup >>>>>>>>>>>>>>>>>>


        # self.transaction_ledger = self.file_manager.file_cabinet.transactions_folder['transactions'] # acces ledger class and all transactons and accounts
        self.transaction_ledger = self.data_stream.get_transactions()
        self.model = TransactionModel(self.transaction_ledger)
        self.transaction_view.setModel(self.model)
        # self.transaction_view.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        self.desktop_layout.addWidget(self.transaction_view)

        self.transaction_view_layout.addLayout(self.desktop_layout)
        # self.transaction_view_layout.addStretch(1)
        
        # self.transaction_view_layout.stretch(1)
        # self.drawer_layout.addWidget(self.drawer)
        # self.drawer_layout.addStretch()
        # self.drawer_layout.addWidget(self.account_drawer)
   
        # self.drawer_layout.addStretch()
   
        self.transaction_view_layout.addLayout(self.drawer_layout)
        
        # self.transaction_view_layout.addLayout(self.account_drawer, stretch = 1)
        # self.transaction_view_layout.addLayout(self.drawer_layout, stretch = 1)
        
        page_layout.addLayout(self.transaction_view_layout)
        page_layout.addStretch(1)


        page_layout.addLayout(forecast_button_layout)

        
            ## <<<<<<<<<<<<<<<<<<< Horizon Animation Setup >>>>>>>>>>>>>>>>>>


        self.animation = QPropertyAnimation(self.horizon_frame, b"geometry")
        self.animation.setDuration(400)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        forecast_button.clicked.connect(self.toggle_header)

        self.system_records.archive_opened.connect(self.display_transactions) ## connect file opened signal to display transactions method
        self.full_horizon_height = self.horizon_frame.sizeHint().height() ## full height of the horizon frame for animation


            ## <<<<<<<<<<<<<<<<<<< Transaction View Style >>>>>>>>>>>>>>>>>>

        
        self.transaction_view.setAlternatingRowColors(True)
        self.transaction_view.setStyleSheet("""
        QTableView {
            background-color: #0f0f0f;
            alternate-background-color: #1a1a1a;
            color: white;
            font-size: 14pt;
        }
    """)
        self.transaction_view.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        # self.fill_accounts()
        account_display = AccountView(self.data_stream)
        accounts_file = QFrame()
        accounts_file.setLayout(account_display.accounts_stack)

        self.desktop_layout.addWidget(accounts_file)
        # self.account_display_button =QPushButton('View Accounts')
        # self.drawer_layout.addWidget(self.account_display_button)
        # self.account_display_button.clicked.connect( lambda : self.desktop_layout.setCurrentIndes(1))
        # self.transaction_view_button =QPushButton('View Transactions')
        # self.drawer_layout.addWidget(self.transaction_view_button)
        # self.transaction_view_button.clicked.connect( lambda : self.desktop_layout.setCurrentIndes(0))
        
        self.account_display_button = QPushButton('View Accounts')
        self.account_display_button.setMinimumWidth(250)
            # entry.setFixedHeight(30)
        self.drawer_layout.addWidget(self.account_display_button)
        self.drawer_layout.setContentsMargins(15, 10, 15, 10)
        # self.my_accounts_view = AccountView(self.file_manager)
        # self.my_accounts_view.fill_accounts
        self.account_display_button.clicked.connect(
            lambda: self.desktop_layout.setCurrentIndex(1)
        )

        self.transaction_view_button = QPushButton('View Transactions')
        self.transaction_view_button.setMinimumWidth(250)
        self.drawer_layout.addWidget(self.transaction_view_button)
        self.transaction_view_button.clicked.connect(
            lambda: self.desktop_layout.setCurrentIndex(0)
        )
    
        print("Table minimum:", self.transaction_view.minimumSizeHint())
        # print("Frame minimum:", frame.minimumSizeHint())

        # accounts_file.setMaximumWidth(1200)
        # self.transaction_view.setMaximumWidth(1200)
        self.transaction_view.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Expanding)
        # accounts_file.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Minimum)

        # <<<<<<<<<<<<<<<<<<<<<<< Methods for Transaction Library >>>>>>>>>>>>>>>>>>>>>>>>>>

                # Build entry fields
        center = QPointF(accounts_file.width()/2, accounts_file.height()/2)
        # radius = min(accounts_file.width(), accounts_file.height())/2
        radius = max(accounts_file.width(), accounts_file.height())
        palette = QPalette()
        gradient = QRadialGradient(center, radius)
        gradient.setColorAt(0, QColor(255, 255, 200, 80))  # warm glow
        gradient.setColorAt(1, QColor(0, 0, 0, 0))         # fade to transparent
        palette.setBrush(QPalette.Window, QBrush(gradient))
        accounts_file.setAutoFillBackground(True)
        accounts_file.setPalette(palette)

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



    def toggle_header(self):
        """
        Toggle the forecast dropdown window to show balances and updates.
        """
        self.animation.stop()
        current_geometry = self.horizon_frame.geometry()
        
        if self.horizon_expanded:
            start_geometry = current_geometry
            end_geometry = QRect(current_geometry.x(), current_geometry.y(), 
                            current_geometry.width(), 0)
        else:
            start_geometry = current_geometry
            end_geometry = QRect(current_geometry.x(), current_geometry.y(), 
                            current_geometry.width(), self.full_horizon_height)
        
        self.animation.setStartValue(start_geometry)
        self.animation.setEndValue(end_geometry)
        self.animation.start()
        self.horizon_expanded = not self.horizon_expanded
    
    # def fill_accounts(self):
    #     account_frame = QFrame()
    #     account_form = QFormLayout()
    #     for account in self.file_manager.file_cabinet.accounts_folder['accounts']:
    #         label = QLabel(account.account_name)
    #         label.setStyleSheet("font-size: 18px; color: white;")
    #         amount = QLabel(str(account.account_balance))
    #         amount.setStyleSheet("font-size: 18px; color: white;")
    #         account_form.addRow(label, amount)
    #         account_frame.setLayout(account_form)
    #     self.desktop_layout.addWidget(account_form)

    # def fill_accounts(self):
    #     asset_liability_account_frame = QFrame()
    #     balance_sheet_account_frame = QFrame()
    #             # Entry frames (instantiate!)
    #     self.asset_entry_frame = QFrame()
    #     self.incomes_frame = QFrame()
    #     account_view_layout = QHBoxLayout()
    #     all_accounts_frame = QFrame()
    #     asset_liability_account_Form = QFormLayout(asset_liability_account_frame)  # parent the layout to the frame
    #     balance_sheet_account_form = QFormLayout(balance_sheet_account_frame)
    #     assets_liabilities = []
    #     incomes_expenses = []
    #     self.asset_liability_entry_layout = QVBoxLayout()
    #     self.balance_sheet_entry_layout = QVBoxLayout()

    #     self.asset_entry_frame.setLayout(self.asset_liability_entry_layout)
    #     self.incomes_frame.setLayout(self.balance_sheet_entry_layout)

    #     for account in self.file_manager.file_cabinet.accounts_folder['accounts']:
    #         acc_type = account.account_type
    #         if acc_type == 'asset' or acc_type == 'liability' or acc_type == 'equity':
    #             assets_liabilities.append(account)
    #         else:
    #             incomes_expenses.append(account)
        
    #     for account in assets_liabilities:
    #         label = QLabel(account.account_name)
    #         label.setStyleSheet("font-size: 18px; color: white;")
    #         amount = QLabel(str(account.account_balance))
    #         amount.setStyleSheet("font-size: 18px; color: white;")
    #         asset_liability_account_Form.addRow(label, amount)

    #     for account in incomes_expenses:
    #         label = QLabel(account.account_name)
    #         label.setStyleSheet("font-size: 18px; color: white;")
    #         amount = QLabel(str(account.account_balance))
    #         amount.setStyleSheet("font-size: 18px; color: white;")
    #         balance_sheet_account_form.addRow(label, amount)
    #     asset_liability_account_frame.setObjectName('account_frame')

    #     for _ in range(len(assets_liabilities)):
    #         entry = QLineEdit()
    #         entry.setStyleSheet("QLineEdit { background: #222; color: white; border: 1px solid #888; padding: 4px; }")
    #         # entry.setFixedWidth(200)
    #         # entry.setFixedHeight(30)
     
    #         self.asset_liability_entry_layout.addWidget(entry)
    #         # entry.setStyleSheet("QLineEdit { background: #222; color: white; border: 1px solid #888; padding: 4px; }")

    #     for _ in range(len(incomes_expenses)):
    #         entry = QLineEdit()
    #         entry.setStyleSheet("QLineEdit { background: #222; color: white; border: 1px solid #888; padding: 4px; }")
  
    #         # entry.setFixedWidth(200)
    #         # entry.setFixedHeight(30)
    #         self.balance_sheet_entry_layout.addWidget(entry)

    #     asset_liability_account_frame.setStyleSheet( """ QFrame#account_frame {
    #                                 border: 3px solid white;}""")
    #     balance_sheet_account_frame.setObjectName('incomes_frame')

    #     balance_sheet_account_frame.setStyleSheet( """ QFrame#incomes_frame {
    #                                 border: 3px solid white;}""")

    #     # No need to call setLayout now (already parented above)
    #     # account_frame.setLayout(account_form)  # not needed
    #     account_view_layout.addWidget(asset_liability_account_frame)
    #     # account_view_layout.addWidget(self.asset_entry_frame)
    #     account_view_layout.addWidget(balance_sheet_account_frame)
    #     # account_view_layout.addWidget(self.incomes_frame)
    #     all_accounts_frame.setLayout(account_view_layout)

    #     self.desktop_layout.addWidget(all_accounts_frame, stretch = 1)  # stacked layout needs a QWidget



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
        # Refresh thei model’s dataset
            self.model.transactions = self.transaction_ledger
        # Notify the view that the data changed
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
# class AccountView:
#     def __init__(self, files):
#         super().__init__()

#         self.file_manager = files
#         self.asset_liability_account_frame = QFrame()
#         self.balance_sheet_account_frame = QFrame()
#         self.asset_entry_frame = QFrame()
#         self.incomes_frame = QFrame()
#         self.account_view_layout = QHBoxLayout()
#         self.all_accounts_frame = QFrame()
#         self.asset_liability_account_Form = QFormLayout(self.asset_liability_account_frame)  # parent the layout to the frame
#         self.balance_sheet_account_form = QFormLayout(self.balance_sheet_account_frame)
#         self.asset_liability_entry_layout = QVBoxLayout()
#         self.balance_sheet_entry_layout = QVBoxLayout()
#         self.assets_liabilities = []
#         self.incomes_expenses = []
        
        


#     def fill_accounts(self):
#         # asset_liability_account_frame = QFrame()
#         # balance_sheet_account_frame = QFrame()
#         # account_view_layout = QHBoxLayout()
#         # all_accounts_frame = QFrame()
#         # asset_liability_account_Form = QFormLayout(asset_liability_account_frame)  # parent the layout to the frame
#         # balance_sheet_account_form = QFormLayout(balance_sheet_account_frame)
#         # assets_liabilities = []
#         # incomes_expenses = []


#         for account in self.file_manager.file_cabinet.accounts_folder['accounts']:
#             acc_type = account.account_type
#             if acc_type == 'asset' or acc_type == 'liability' or acc_type == 'equity':
#                 self.assets_liabilities.append(account)
#             else:
#                 self.incomes_expenses.append(account)
        
#         for account in self.assets_liabilities:
#             label = QLabel(account.account_name)
#             label.setStyleSheet("font-size: 18px; color: white;")
#             amount = QLabel(str(account.account_balance))
#             amount.setStyleSheet("font-size: 18px; color: white;")
#             self.asset_liability_account_Form.addRow(label, amount)

#         for account in self.incomes_expenses:
#             label = QLabel(account.account_name)
#             label.setStyleSheet("font-size: 18px; color: white;")
#             amount = QLabel(str(account.account_balance))
#             amount.setStyleSheet("font-size: 18px; color: white;")
#             self.balance_sheet_account_form.addRow(label, amount)
#         self.asset_liability_account_frame.setObjectName('account_frame')

#         self.asset_liability_account_frame.setStyleSheet( """ QFrame#account_frame {
#                                     border: 3px solid white;}""")
#         self.balance_sheet_account_frame.setObjectName('incomes_frame')

#         self.balance_sheet_account_frame.setStyleSheet( """ QFrame#incomes_frame {
#                                     border: 3px solid white;}""")

#         # No need to call setLayout now (already parented above)
#         # account_frame.setLayout(account_form)  # not needed
#         self.add_entry_fields()
#         self.asset_entry_frame.setLayout(self.asset_liability_entry_layout)
#         self.incomes_frame.setLayout(self.balance_sheet_entry_layout)
#         self.account_view_layout.addWidget(self.asset_liability_account_frame)
#         self.account_view_layout.addWidget(self.asset_entry_frame)
#         self.account_view_layout.addWidget(self.balance_sheet_account_frame)
#         self.account_view_layout.addWidget(self.incomes_frame)
#         self.all_accounts_frame.setLayout(self.account_view_layout)
        


#     def add_entry_fields(self):
#         for i in range(len(self.assets_liabilities)):
#             entry = QLineEdit()
#             entry.setFixedWidth(200)  # locks width to 200px
#             entry.setFixedHeight(30)
#             self.asset_liability_entry_layout.addWidget(entry)

#         for i in range(len(self.incomes_expenses)):
#             entry = QLineEdit()
#             entry.setFixedWidth(200)  # locks width to 200px
#             entry.setFixedHeight(30)
#             self.balance_sheet_entry_layout.addWidget(entry)

    


        # self.desktop_layout.addWidget(self.all_accounts_frame)  # stacked layout needs a QWidget

class AccountView(QWidget):
    def __init__(self, files):
        super().__init__()


        self.data_stream = files
        # Top container
        self.all_accounts_frame = QFrame()
        self.account_view_layout = QHBoxLayout(self.all_accounts_frame)
        self.top_tier_layout = QHBoxLayout()
        self.bottom_tier_layout =QHBoxLayout()
        self.accounts_stack = QStackedLayout(self.all_accounts_frame)
        # Data frames
        self.asset_account_frame = QFrame()
        self.liability_account_frame = QFrame()
        self.equity_account_frame = QFrame()
        self.income_account_frame = QFrame()
        self.expense_account_frame = QFrame()

        self.asset_account_form = QFormLayout(self.asset_account_frame)
        self.liability_account_form = QFormLayout(self.liability_account_frame)
        self.equity_account_form = QFormLayout(self.equity_account_frame)
        self.income_account_form = QFormLayout(self.income_account_frame)
        self.expense_account_form = QFormLayout(self.expense_account_frame)
        self.account_view_layout.setSpacing(5) 
        # self.asset_account_form.setFieldGrowthPolicy(QFormLayout.FieldsStayAtSizeHint)
        # self.all_accounts_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Maximum)
        # self.asset_account_frame.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Preferred)
        # # self.asset_account_frame.setMaximumWidth(500)
        # self.liability_account_frame.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        
        # self.equity_account_frame.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        
        # self.income_account_frame .setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        
        # self.expense_account_frame.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        self.assets_accounts= []
        self.liability_accounts = []
        self.equity_accounts = []
        self.income_accounts = []
        self.expense_accounts = []

        

        self.fill_accounts()
        
        self.accounts_ledger = [self.assets_accounts, self.liability_accounts, 
                                self.equity_accounts, self.income_accounts, self.expense_accounts]
        
        self.all_forms = [self.asset_account_form, self.liability_account_form, self.equity_account_form, 
                          self.income_account_form, self.expense_account_form]
        
        for i, (account, form) in enumerate(zip(self.accounts_ledger, self.all_forms), start = 0):
            self.set_account_labels(account, form)




        self.asset_account_frame.setObjectName('asset_frame')
        # self.asset_account_frame.setStyleSheet("QFrame#asset_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none; background-color: #9F8C76;}")
        self.asset_account_frame.setStyleSheet("QFrame#asset_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none; }")
#         self.asset_account_frame.setStyleSheet("""
#     QFrame#asset_frame {
#     background-color: #f5f0e6;   /* parchment beige */
#     border: 2px solid #5a4632;   /* leather brown */
#     border-radius: 6px;
# }
                                            
# """)


        self.liability_account_frame.setObjectName('liability_frame')
        self.liability_account_frame.setStyleSheet("QFrame#liability_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")
#         self.asset_account_frame.setStyleSheet("""
        self.equity_account_frame.setObjectName('equity_frame')
        self.equity_account_frame.setStyleSheet("QFrame#equity_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")
#         self.asset_account_frame.setStyleSheet("""
        self.income_account_frame.setObjectName('income_frame')
        self.income_account_frame.setStyleSheet("QFrame#income_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")
#         self.asset_account_frame.setStyleSheet("""
        self.expense_account_frame.setObjectName('expense_frame')
        self.expense_account_frame.setStyleSheet("QFrame#expense_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")
#         self.asset_account_frame.setStyleSheet("""
        



        

        # Assemble row (give data frames stretch so entry columns keep their width)
        self.accounts_stack.addWidget(self.asset_account_frame)
        self.accounts_stack.addWidget(self.liability_account_frame)
        self.accounts_stack.addWidget(self.equity_account_frame)
        self.accounts_stack.addWidget(self.income_account_frame)
        self.accounts_stack.addWidget(self.expense_account_frame)

        # self.account_view_layout.addWidget(self.asset_account_frame)
        # self.account_view_layout.addWidget(self.liability_account_frame)
        # self.account_view_layout.addWidget(self.equity_account_frame)
        # self.account_view_layout.addWidget(self.income_account_frame)
        # self.account_view_layout.addWidget(self.expense_account_frame)
        self.account_view_layout.setSpacing(25) 
        # self.account_view_layout.addLayout(self.top_tier_layout)
        # self.account_view_layout.addLayout(self.bottom_tier_layout)

        self.asset_account_form.setHorizontalSpacing(25)
        self.liability_account_form.setHorizontalSpacing(25)
        self.equity_account_form.setHorizontalSpacing(25)
        self.income_account_form.setHorizontalSpacing(25)
        self.expense_account_form.setHorizontalSpacing(25)

        self.asset_account_form.setVerticalSpacing(15)
        self.liability_account_form.setVerticalSpacing(15)
        self.equity_account_form.setVerticalSpacing(15)
        self.income_account_form.setVerticalSpacing(15)
        self.expense_account_form.setVerticalSpacing(15)

        self.asset_account_form.setContentsMargins(10, 10, 10, 10)
        self.liability_account_form.setContentsMargins(10, 10, 10, 10)
        self.equity_account_form.setContentsMargins(10, 10, 10, 10)
        self.income_account_form.setContentsMargins(10, 10, 10, 10)
        self.expense_account_form.setContentsMargins(10, 10, 10, 10)

        print("Form minimum:", self.asset_account_form.minimumSize())

    def fill_accounts(self):
        # Split accounts
        accounts = self.data_stream.file_manager.file_cabinet.accounts_folder['accounts']
        # account_balances = self.data_stream.file_manager.get_account_balances()
        for account in accounts:
            if account.account_type == 'asset':
                self.assets_accounts.append(account)
            elif account.account_type == 'liability':
                self.liability_accounts.append(account)
            elif account.account_type == 'equity':
                self.equity_accounts.append(account)
            elif account.account_type == 'income':
                self.income_accounts.append(account)
            elif account.account_type == 'expense':
                self.expense_accounts.append(account)


    def show_popup(self, name, amount):
        print(f"Name of Account:   {name}")
        print(f"Balance of Account:  {amount}")

        dialog = BalanceCard(name, amount)
        return dialog
        # if dialog.exec() == QDialog.Accepted:
        #     amount = dialog.get_input()
        #     if amount:
        #         QMessageBox.information(self, "Hello", f"Balance, {amount}!")
        #     else:
        #         QMessageBox.warning(self, "Warning", "You didn't enter a balance.")


    def set_account_labels(self, accounts_list, form):
        for account in accounts_list:
            row_frame = QFrame()
            layout = QHBoxLayout(self)
            
            label = QLabel(account.account_name)
            label.setStyleSheet( "font-family: 'Georgia'; font-size: 24px; font-weight: bold; color: #4682b4"  
)           
#             label.setStyleSheet( "font-family: 'Georgia'; font-size: 24px; font-weight: bold; color: black"  
# )
      
#             label.setStyleSheet( "font-family: 'Georgia'; font-size: 22px; color: #FFFFF0"  
# )
      
            # shadow = QGraphicsDropShadowEffect()
            # shadow.setBlurRadius(4)       # soft halo
            # shadow.setOffset(0, 0)        # centered
            # shadow.setColor(QColor("#000000"))
            # label.setGraphicsEffect(shadow)

            # label.setFixedWidth(150)
            amount = QLabel("$" + str(account.account_balance))
            # amount = QPushButton(amount_string)
            amount.setAlignment(Qt.AlignRight)
            # amount.setFixedWidth(150)
            amount.setStyleSheet("font-size: 20px; color: gold;")
            layout.addWidget(label)
            layout.addStretch()
            layout.addWidget(amount)
            row_frame.setLayout(layout)
            def make_handler(acc=account, row = row_frame):
                def handler(event):
                    print(f"Slip opened for {acc.account_name}")
                # here you can call self.openSlip(acc) or similar
                    # pop_up = partial(self.show_popup(str(account.account_name), str(account.account_balance) ) )
                    pop_up = partial(self.show_popup, acc.account_name, str(acc.account_balance))
                    popup = self.show_popup(acc.account_name, str(acc.account_balance))
                    global_pos = row.mapToGlobal(QPoint(0, row.height()))
                    popup.move(global_pos)
                    popup.show()
                    global_pos = row.mapToGlobal(QPoint(0, row.height()))
                    pop_up.move(global_pos + QPoint(2, row.height() + 100))
                   
                return handler
            row_frame.mousePressEvent = make_handler(account, row_frame)
            form.addRow(row_frame)
            
            # amount.clicked.connect( partial(self.show_popup, account.account_name, str(account.account_balance)))
        # Populate forms
        # for account in self.assets_liabilities:
        #     label = QLabel(account.account_name)
        #     label.setStyleSheet("font-size: 18px; color: white;")
        #     amount = QLabel(str(account.account_balance))
        #     amount.setStyleSheet("font-size: 18px; color: white;")
        #     self.asset_liability_account_form.addRow(label, amount)

        # for account in self.incomes_expenses:
        #     label = QLabel(account.account_name)
        #     label.setStyleSheet("font-size: 18px; color: white;")
        #     amount = QLabel(str(account.account_balance))
        #     amount.setStyleSheet("font-size: 18px; color: white;")
        #     self.balance_sheet_account_form.addRow(label, amount)

        # Style frames
        # self.asset_liability_account_frame.setObjectName('account_frame')
        # self.asset_liability_account_frame.setStyleSheet("QFrame#account_frame { border: 3px solid white; }")

        # self.balance_sheet_account_frame.setObjectName('incomes_frame')
        # self.balance_sheet_account_frame.setStyleSheet("QFrame#incomes_frame { border: 3px solid white; }")

        # # Build entry fields
        

        # # Assemble row (give data frames stretch so entry columns keep their width)
        # self.account_view_layout.addWidget(self.asset_liability_account_frame, 1)
        # self.account_view_layout.addWidget(self.asset_entry_frame, 0)
        # self.account_view_layout.addWidget(self.balance_sheet_account_frame, 1)
        # self.account_view_layout.addWidget(self.incomes_frame, 0)

        # Make sure all_accounts_frame is added to a visible parent later:
        # e.g., self.desktop_layout.addWidget(self.all_accounts_frame)




    def add_entry_fields(self):
        print(f"the range of the accounts is {range(len(self.assets_liabilities))}")
        for _ in range(len(self.assets_liabilities)):
            entry = QLineEdit()
            entry.setStyleSheet("QLineEdit { background: #222; color: white; border: 1px solid #888; padding: 4px; }")
            # entry.setFixedWidth(200)
            # entry.setFixedHeight(30)
            entry.setMinimumWidth(200)
     
            self.asset_liability_entry_layout.addWidget(entry)
            # entry.setStyleSheet("QLineEdit { background: #222; color: white; border: 1px solid #888; padding: 4px; }")

        for _ in range(len(self.incomes_expenses)):
            entry = QLineEdit()
            entry.setStyleSheet("QLineEdit { background: #222; color: white; border: 1px solid #888; padding: 4px; }")

            # entry.setFixedWidth(200)
            # entry.setFixedHeight(30)
            self.balance_sheet_entry_layout.addWidget(entry)
            

        
class BalanceCard(QDialog):
    def __init__(self, account : str, amount : str, parent = None):
        super().__init__(parent)
        self.setWindowTitle("Update Balance")
        self.setModal(True) 
        self.setGeometry(0, 0, 800, 200)
        self.account_name = account
        self.account_balance = amount

        self.card_frame = QFrame()
        self.card_frame.setObjectName('card_frame')
        self.card_frame.setStyleSheet( """ QFrame#card_frame { border-bottom: 2px solid black;}""")
        self.card_layout = QHBoxLayout()
        self.card_frame.setLayout(self.card_layout)
        self.account_label = QLabel(self.account_name) if self.account_name else QLabel(' ')
        self.balance_entry = QLineEdit()
        self.balance_entry.setPlaceholderText(self.account_balance) if self.account_balance else self.balance_entry.setPlaceholderText('0')
        self.dialogue_layout = QVBoxLayout()

        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self.accept)  # OK clicked
        self.button_box.rejected.connect(self.reject)  # Cancel clicked)

        self.card_layout.addWidget(self.account_label)
        # self.card_layout.addStretch()
        self.card_layout.addWidget(self.balance_entry)
        self.dialogue_layout.addWidget(self.card_frame)
        self.dialogue_layout.addWidget(self.button_box)
        self.setLayout(self.dialogue_layout)



class RowWidget(QFrame):
    def __init__(self, label_text, amount_text, parent=None):
        super().__init__(parent)
        self.setStyleSheet("background: transparent; border: none;")
        layout = QHBoxLayout(self)
        label = QLabel(label_text)
        label.setStyleSheet("color: #4682b4; font: bold 24px;")
        amount = QLabel(amount_text)
        amount.setStyleSheet("color: white; font: 24px;")
        layout.addWidget(label)
        layout.addStretch()
        layout.addWidget(amount)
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
