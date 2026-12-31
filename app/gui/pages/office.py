
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Office Module - Financial Development Application
Author: Zharon Drechesel
Date: 2023-10-01
Version: 1.0.0

The Office application page handles account and transaction management,
including transaction entry, account management, and reporting tasks.
"""

# ============================================================================
# IMPORTS
# ============================================================================

# PySide6 Widgets
from PySide6.QtWidgets import (
    QVBoxLayout, QHBoxLayout, QStackedLayout, QFormLayout,
    QWidget, QTableView, QFrame, QLabel, QPushButton, QLineEdit,
    QSizePolicy, QStackedWidget, QHeaderView
)

# PySide6 Core
from PySide6.QtCore import Qt, QPropertyAnimation, QPoint

# PySide6 GUI
from PySide6.QtGui import QColor, QPalette, QBrush, QRadialGradient, QFont

# Internal imports
from ..skyline import SkyLine
from ..gui.transaction_model import TransactionModel
from ..gui.accounts_view import AccountView
from ..gui.components.communications import Communications
from ..gui.components.office_environment import OfficeEnvironment
from ..accounting.accounting2 import Accounting



# ============================================================================
# MAIN OFFICE CLASS
# ============================================================================

class Office(QWidget):
    """
    The Office application page for account and transaction management.
    
    This page is dedicated to transaction entry, account management, 
    all report tasks and any action-related events.

    Attributes
    ----------
    horizon_expanded : bool
        Signal for expansion of the horizon frame, integrated logic
    """
    
    horizon_expanded = True
    
    def __init__(self, system_records, data_manager, controller, comm):
        """
        Initialize the Office page.

        Parameters
        ----------
        system_records : class
            Main file management class for shared access
        data_manager : class
            Connection to data manager for notifications and updates
        controller : class
            Application controller
        """

        super().__init__()
        
        # ===================================================================
        #                       INITIALIZE DATA STREAMS
        # ===================================================================


        self.system_records = system_records
        self.data_stream = data_manager
        # self.accounting = Accounting(self.data_stream)
        self.transaction_ledger = self.data_stream.get_transactions()
        
        
        # Connect signals
        self.data_stream.active.connect(self.test_stream)
        self.system_records.archive_opened.connect(self.display_transactions)
        
        # ===================================================================
        #                   INITIALIZE SKYLINE HEADER
        # ===================================================================
        

        skyline = SkyLine(self.data_stream)
        skyline.set_header_content()
        
        # ====================================================================
        #                           CREATE LAYOUTS
        # ====================================================================
        
        page_layout = QVBoxLayout()
        self.page_options_layout = QVBoxLayout()
        self.table_of_contents_layout = QHBoxLayout()
        self.binder_layout = QVBoxLayout()
        self.desktop_layout = QStackedLayout()
        # self.communications_stack =QStackedWidget()
        


        # ====================================================================
        #               CREATE FULL PAGE WIDGET WITH GRADIENT
        # ====================================================================

        self.communications = comm
        # self.office_environment = OfficeEnvironment()
        self.full_page_widget = QFrame()
        self.full_page_layout = QHBoxLayout()
        self.contents_widget  = QFrame()
        self.desktop_widget = QFrame()
        self.page_binder = QFrame()
        self.full_page_widget.setLayout(self.full_page_layout)
        self.contents_widget.setLayout(self.table_of_contents_layout)
        self.desktop_widget.setLayout(self.desktop_layout)
        self._apply_gradient_background()
        
        self._create_transaction_view()
        
        self._create_account_view()
        self._create_navigation_buttons()
        self._create_content_buttons()
        

                # ====================================================================
        #                           CREATE WIDGETS
        # ====================================================================
        
        # self._open_office_environment()
        # self._fill_transaction_environment()
        # self._fill_account_environment()
        
        # ====================================================================
        # ASSEMBLE LAYOUTS
        # ====================================================================
        self.page_binder.setFrameShape(QFrame.VLine)
        self.page_binder.setFrameShadow(QFrame.Raised)
        
        self.page_binder.setLineWidth(2)
        self.page_binder.setObjectName('page_binder')
        self.binder_layout.addWidget(self.page_binder, 1)
        # Assemble transaction view area
        self.full_page_layout.addLayout(self.page_options_layout)
        self.full_page_layout.addLayout(self.binder_layout)
        self.full_page_layout.addWidget(self.desktop_widget)
        self.full_page_layout.addWidget(self.communications)
        # self.communications.add_environment(self.office_environment)
        # self._fill_account_environment()/
        # self.full_page_layout.addStretch()

        self.full_page_layout.setSpacing(15)
        
        # Assemble full page       
        page_layout.addWidget(skyline)
        # page_layout.addWidget(self.contents_widget)
        page_layout.addWidget(self.full_page_widget, 1)  # allow vertical stretch

        
        # Add forecast button
        forecast_button_layout = QHBoxLayout()
        forecast_button = QPushButton("forecast")
        forecast_button.clicked.connect(skyline.toggle_header)
        forecast_button_layout.addWidget(forecast_button)
        page_layout.addLayout(forecast_button_layout)
        # page_layout.addStretch()
        self.setLayout(page_layout)
    
    # ========================================================================
    # WIDGET CREATION METHODS
    # ========================================================================
    
    def _create_transaction_view(self):
        """Create and configure the transaction table view."""
        self.transaction_view = QTableView()
        self.model = TransactionModel(self.transaction_ledger)
        self.transaction_view.setModel(self.model)
        
        # Configure appearance
        self.transaction_view.setAlternatingRowColors(False)
        self.transaction_view.setStyleSheet("""
            QTableView {
                background: transparent;
                color: beige;
                font-size: 14pt;
            }
        """)
        self.transaction_view.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.transaction_view.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        
        # Add to desktop layout
        self.desktop_layout.addWidget(self.transaction_view)

    def _fill_account_environment(self):
                # Create form fields
        account_environment = QFrame()
        self.accounts_environment_layout = QVBoxLayout()
        self.slip_form = QFormLayout()
        header_title = QLabel('Update Account Balances')
        self.account_slip_label = QLabel('Update Account:')
        self.amount_slip_label = QLabel('Total:')
        self.account_slip_entry = QLineEdit()
        self.amount_slip_entry = QLineEdit()
        self.submit_account_update_button = QPushButton('Submit')
        
        # Style labels
        label_style = "color: #4CAF50; font-size: 22px; font-family: Georgia;"
        self.account_slip_label.setStyleSheet(label_style)
        self.amount_slip_label.setStyleSheet(label_style)
        
        # # Add to form
        # self.slip_form.addRow(self.account_slip_label, self.account_slip_entry)
        # self.slip_form.addRow(self.amount_slip_label, self.amount_slip_entry)
        
        # Configure sizing
        self.amount_slip_entry.setMinimumWidth(60)
        self.account_slip_entry.setMinimumWidth(60)
        self.account_slip_entry.setMaximumWidth(100)
        self.amount_slip_entry.setMaximumWidth(100)

                # Add to form
        self.slip_form.addRow(self.account_slip_label, self.account_slip_entry)
        self.slip_form.addRow(self.amount_slip_label, self.amount_slip_entry)
        self.accounts_environment_layout.addLayout(self.slip_form)
        self.accounts_environment_layout.addWidget(self.submit_account_update_button)
        self.account_slip_entry.returnPressed.connect(self.amount_slip_entry.setFocus)
        self.amount_slip_entry.returnPressed.connect(self.submit_account_update_button.setFocus)
        self.submit_account_update_button.clicked.connect(self.submit_account_update_request)
        account_environment.setLayout(self.accounts_environment_layout)
        self.communications.communications_stack.addWidget(account_environment)
        
    def open_communications(self):
        open_label = QLabel('Open Channel')

    def _open_office_environment(self):
        self.office_environment = QWidget()
        self.office_environment_layout = QVBoxLayout()
        self.header_layout = QHBoxLayout()
        self.desk_drawers = QStackedLayout()
        
        
        self.button_row_one = QHBoxLayout()
        self.button_row_two = QHBoxLayout()
        self.drawer_layout = QVBoxLayout()

        
        self.header_title = QLabel("Office Space")
    
        self.header_title.setStyleSheet("""QLabel {color: lightblue; font-size: 24px; font-family: Georgia;}""")
        self.message_label = QLabel("Use the query bar to select one of the options below")
        self.message_label.setStyleSheet("""QLabel {color: #118C4F; font-size: 18px; font-family: Georgia; font-style: italics;}""")
        
        self.manage_accounts_frame = QFrame()
        self.manage_trasactions_frame = QFrame()
        self.manage_accounts_button = QPushButton('Manage Accounts')
        self.manage_transactions_button = QPushButton('Manage Transactions')

        self.manage_accounts_frame.setLayout(self.drawer_layout)

    
        self.button_row_one.addWidget(self.manage_accounts_button)
        self.button_row_one.addWidget(self.manage_transactions_button)
        self.drawer_layout.addLayout(self.button_row_one)
        self.drawer_layout.addLayout(self.button_row_two)
        self.desk_drawers.addWidget(self.manage_accounts_frame)

        self.header_layout.addWidget(self.header_title)
        self.header_layout.addStretch()
        self.office_environment_layout.addLayout(self.header_layout)
        self.office_environment_layout.addWidget(self.message_label)
        self.office_environment_layout.addLayout(self.drawer_layout)
        self.office_environment_layout.addLayout(self.desk_drawers)

        self.office_environment.setLayout(self.office_environment_layout)
        # self.communications.communications_stack.addWidget(office_environment)
        self.communications.interactive_layout.addWidget(self.office_environment)
        self.communications.interactive_layout.addWidget(self.communications.communications_stack)
        self.manage_transactions_button.clicked.connect(self.show_transaction_drawer)
        self.manage_accounts_button.clicked.connect(self.show_account_drawer)

    def show_account_drawer(self):
        self.communications.communications_stack.setCurrentIndex(1)
    
    def show_transaction_drawer(self):
        self.communications.communications_stack.setCurrentIndex(0)
    def submit_account_update_request(self):
        pass
    def _fill_transaction_environment(self):

        self.transaction_entry_frame = QFrame()
        self.transaction_entry_layout = QFormLayout(self.transaction_entry_frame)
        
        transaction_header = QLabel('Create a Transaction')
        transaction_header.setStyleSheet(""" QLabel {color: white; font-size: 16; font-family: Georgia;}""")

        self.t_labels = [QLabel('Type:'),
        QLabel('Date:'),
        QLabel('Amount:'),
        QLabel('Account:'),
        QLabel('Description')]

        self.t_entries = [
        QLineEdit(),
        QLineEdit(),
        QLineEdit(),
        QLineEdit(),
        QLineEdit()]
        
        for i, (key, label)  in enumerate(zip(self.t_labels, self.t_entries)): 
            self.transaction_entry_layout.addRow(key, label)
        # self.slip_form(self.transaction_entry_frame)
        self.communications.communications_stack.addWidget(self.transaction_entry_frame)
    def _create_account_view(self):
        """Create the account view and add to desktop layout."""
        # account_display = AccountView(self.data_stream)
        self.accounts_file = AccountView(self.data_stream)#QFrame()
        # accounts_file.setMaximumHeight(450)
        self.accounts_file.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        
        # accounts_file.setLayout(account_display.accounts_stack)
        v_layout = QVBoxLayout()

        h_layout = QHBoxLayout()
        h_layout.addWidget(self.accounts_file)
        push_widget = QWidget()
        push_widget.setLayout(h_layout)
        
        v_layout.addWidget(self.contents_widget)
        v_layout.addWidget(push_widget)
        final_widget = QWidget()
        final_widget.setLayout(v_layout)
        
        # h_layout.addWidget(push_widget)
        self.desktop_layout.addWidget(final_widget)
        
    def _create_navigation_buttons(self):
        """Create navigation buttons for switching between views."""
        # Create font for buttons
        font = QFont()
        font.setFamily("Georgia")
        font.setPointSize(20)
        font.setBold(True)
        font.setItalic(True)
        
        button_style = """
            QPushButton {
                border: 0px;
                background: transparecontent_buttons_layoutnt;
                color: white;
                padding-right: 10px;
            }
        """
        
        # Transaction display button
        self.transaction_display_button = QPushButton("Transactions")
        self.transaction_display_button.setFont(font)
        self.transaction_display_button.setStyleSheet(button_style)
        self.transaction_display_button.clicked.connect(
            lambda: self.desktop_layout.setCurrentIndex(0)
        )
        
        # Account display button
        self.account_display_button = QPushButton("Accounts")
        self.account_display_button.setFont(font)
        self.account_display_button.setStyleSheet(button_style)
        self.account_display_button.clicked.connect(
            lambda: self.desktop_layout.setCurrentIndex(1)
        )

        # Add to layout
        self.page_options_layout.setContentsMargins(5, 5, 5, 5)
        self.page_options_layout.addWidget(self.transaction_display_button)
        self.page_options_layout.addWidget(self.account_display_button)
        self.page_options_layout.addStretch()
    
    def _create_content_buttons(self):
        """Create table of contents buttons for account categories."""
        # Create font
        font = QFont()
        font.setFamily("Georgia")
        font.setPointSize(18)
        font.setBold(True)
        font.setItalic(True)
        
        button_style = """
            QPushButton {
                border: 0px;
                background-color: #0f0f0f;
                color: white;
                padding-right: 10px;
            }
        """
        
        # Create buttons dictionary
        self.content_buttons = {
            'asset_content_button': QPushButton("Assets"),
            'liability_content_button': QPushButton('Liabilities'),
            'equity_content_button': QPushButton('Equity'),
            'incomes_content_button': QPushButton('Income'),
            'expense_content_button': QPushButton('Expense'),
            'update_balances_button': QPushButton('update')
        }
        
        # Style and add buttons
        for button in self.content_buttons.values():
            button.setStyleSheet(button_style)
            button.setFont(font)
            self.table_of_contents_layout.addWidget(button)
        
        # Connect signals (placeholder - requires account_display reference)
        self.content_buttons['asset_content_button'].clicked.connect(
            lambda: self.accounts_file.accounts_stack.setCurrentIndex(0)
        )
        self.content_buttons['liability_content_button'].clicked.connect(
            lambda: self.accounts_file.accounts_stack.setCurrentIndex(1)
        )
    
        self.content_buttons['update_balances_button'].clicked.connect(
            lambda: self.accounts_file.accounts_stack.setCurrentIndex(5)
        )
    def _apply_gradient_background(self):
        """Apply radial gradient background to the full page widget."""
        center = QPoint(self.full_page_widget.width() / 2, 
                        self.full_page_widget.height() / 2)
        radius = max(self.full_page_widget.width() +200, self.full_page_widget.height())
        
        gradient = QRadialGradient(center, radius)
        gradient.setColorAt(0, QColor(255, 255, 200, 80))  # warm glow
        gradient.setColorAt(1, QColor(0, 0, 0, 0))  # fade to transparent
        
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(gradient))
        self.full_page_widget.setAutoFillBackground(True)
        self.full_page_widget.setPalette(palette)
    
    # ========================================================================
    # PUBLIC METHODS
    # ========================================================================


    # def generate_transaction(self):

    
    # def generate_transaction_data(self, accounts_list, transactions):
    #     if transactions is None:
    #         transactions = Accounting.Transactions()

    #     # uses the specified account name to retrieve the account code, a parameter for the tranwsaction instance
    #     account_name = self.entries[3].get() 
    #     double_entry = self.entries[4].get()


    #     transaction_data = {
            
    #         'transaction_number': transactions.generate_transaction_number(), # auto genterate next transaction number
    #         'transaction_type': self.entries[0].get(),
    #         'transaction_date': datetime.strptime(self.entries[1].get(), "%m/%d/%Y").date(),
    #         'transaction_amount': self.entries[2].get(), 
    #         'transaction_classifier': '',
    #         'description': self.entries[5].get(),
    #         'account_code': '',
    #         'account_number': ''
            
 
    #     }
        
    #     return double_entry, transaction_data
    
    def display_transactions(self, is_open):
        """
        Display all transactions in the table view.

        Parameters
        ----------
        is_open : bool
            Signal indicating if file is loaded
        """
        if is_open:
            self.model.transactions = self.transaction_ledger
            self.model.layoutChanged.emit()
    
    def test_stream(self, active: bool):
        """
        Test data stream connection.

        Parameters
        ----------
        active : bool
            Whether the data stream is active
        """
        if active:
            print("Test data stream function")
        else:
            print("Data stream inactive")
    
    def check_test(self, test: bool):
        """Test signal connection."""
        if test:
            print("You have connected to the signal.....")
    
    def create_row(self, text):
        """
        Create a single row widget with the given text.
        
        Parameters
        ----------
        text : str
            Text to display in the row
            
        Returns
        -------
        QFrame
            The created row widget
        """
        row_widget = QFrame()
        row_widget.setFrameShape(QFrame.StyledPanel)
        row_layout = QVBoxLayout(row_widget)
        
        label = QLabel(text)
        label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        row_layout.addWidget(label)
        
        return row_widget

    def assemble_communications_interface(self):
        accounts_content = QFrame()
        transaction_content = QFrame()
        accounts_content_layout = QHBoxLayout()
        transactions_content_layout = QHBoxLayout()
        account_page_layout = QVBoxLayout()
        transaction_page_layout = QVBoxLayout()

        
        accounts_section_label = QLabel("Account Options")
        transaction_section_label = QLabel('Transaction Management')

        # style label
        accounts_section_label.setStyleSheet(""" QLabel {
                                    color: white;
                                    font-size: 18px;
                                    font-family: georgia; }""")
        
        transaction_section_label.setStyleSheet(""" QLabel {
                                color: white;
                                font-size: 18px;
                                font-family: georgia; }""")
        
        # transaction_content.addWidget(transaction_section_label)
        # accounts_content.addWidget(accounts_section_label)
        # account_page_layout.addLayout(accounts_content_layout, 1)
        # transaction_page_layout.addLayout(transactions_content_layout,1)
        accounts_content_layout.addWidget(accounts_section_label)
        transactions_content_layout.addWidget(transaction_section_label)
        transaction_content.setLayout(transaction_page_layout)
        accounts_content.setLayout(account_page_layout)

        self.communications_stack.addWidget(transaction_content)
        self.communications_stack.addWidget(accounts_content)
        
# ============================================================================
# DRAWER CLASS
# ============================================================================

class Drawer(QWidget):
    """
    Collapsible drawer widget for displaying account information.
    
    Parameters
    ----------
    title : str
        Title displayed on the drawer button
    files : object
        File manager instance containing account data
    """
    
    def __init__(self, title, files):
        super().__init__()
        
        self.button = QPushButton(title)
        self.content = QFrame()
        self.content.setMaximumHeight(0)  # Start collapsed
        self.file_manager = files
        
        # Setup animation
        self.anim = QPropertyAnimation(self.content, b"maximumHeight")
        self.anim.setDuration(300)
        
        # Connect button
        self.button.clicked.connect(self.toggle)
        
        # Setup layout
        layout = QVBoxLayout(self)
        layout.addWidget(self.button)
        layout.addWidget(self.content, stretch=1)
        
        self.fill_drawer()
    
    def fill_drawer(self):
        """Populate the drawer with account information."""
        account_layout = QFormLayout()
        
        for account in self.file_manager.file_cabinet.accounts_folder['accounts']:
            label = QLabel(account.account_name)
            label.setStyleSheet("font-size: 18px; color: white;")
            
            amount = QLabel(str(account.account_balance))
            amount.setStyleSheet("font-size: 18px; color: white;")
            
            account_layout.addRow(label, amount)
        
        self.content.setLayout(account_layout)
    
    def toggle(self):
        """Toggle the drawer open/closed with animation."""
        if self.content.maximumHeight() == 0:
            # Open
            self.anim.setStartValue(0)
            self.anim.setEndValue(self.content.sizeHint().height())
        else:
            # Close
            self.anim.setStartValue(self.content.maximumHeight())
            self.anim.setEndValue(0)
        
        self.anim.start()


# class Environment(QFrame):
#     def __init__(self, parent = None):
#         super().__init__(parent)
#         self.setObjectName('BaseEnvironment')

#         self.name = "Zharon"

# class OfficeEnvironment(Environment):
#     def __init__(self, parent = None):
#         super().__init__(parent)
#         self.setObjectName('OfficeEnvironment')

#         self.office_environment_layout = QVBoxLayout()
#         self.header_layout = QHBoxLayout()
#         self.desk_drawers = QStackedLayout()
#         self.row_one_layout = QHBoxLayout()
#         self.row_two_layout = QHBoxLayout()
#         self.options_layout = QVBoxLayout()


#         # manage_accounts_button = QPushButton('Manage Accounts')
#         # manage_transactions_button = QPushButton('Manage Transactions')
#         # manage_accounts_button.setStyleSheet( """ QPushButton {background-color: #000000; border: 0px} """)
#         # font = QFont('Georgia', 18)
#         # manage_transactions_button.setStyleSheet( """ QPushButton {background-color: #000000; border: 0px} """)
#         # manage_accounts_button.setFont(font)
#         # manage_transactions_button.setFont(font)


#         header_title = QLabel("Office Space")
    

#         header_title.setStyleSheet("""QLabel {color: lightblue; font-size: 24px; font-family: Georgia;}""")
#         message_label = QLabel("Use the query bar or select one of the options")
#         message_label.setStyleSheet("""QLabel {color: #118C4F; font-size: 18px; font-family: Georgia; font-style: italics;}""")

#         self.header_layout.addWidget(header_title)
#         self.header_layout.addStretch()

#         self.row_one_layout.addWidget(self.manage_accounts_button)
#         self.row_one_layout.addWidget(manage_transactions_button)
#         self.options_layout.addLayout(self.row_one_layout)
#         self.office_environment_layout.addLayout(self.header_layout)
#         self.office_environment_layout.addWidget(message_label)
#         self.office_environment_layout.addLayout(self.options_layout)
#         # self.office_environment_layout.addLayout(self.drawer_layout)
#         # self.office_environment_layout.addLayout(self.desk_drawers)

#     def fill_drawer(self):
#         drawer = Drawer()

class Drawer(QFrame):
    def __init__(self):
        super().__init__()
        self.setObjectName('BaseDrawer')
        drawer_layout = QVBoxLayout()
        self.setLayout(drawer_layout)
        self.manage_accounts_frame = QFrame()
        manage_trasactions_frame = QFrame()
        manage_accounts_button = QPushButton('Manage Accounts')
        manage_transactions_button = QPushButton('Manage Transactions')

class TransactionsDrawer(Drawer):
    def __init__(self):
        super().__init__()




# class OptionDrawer(Drawer):
#     def __init__(self, parent = None):
#         super().__init__()

        
#         manage_accounts_button = QPushButton('Manage Accounts')
#         manage_transactions_button = QPushButton('Manage Transactions')
#         manage_accounts_button.setStyleSheet( """ QPushButton {background-color: #000000; border: 0px} """)
#         font = QFont('Georgia', 18)
#         manage_transactions_button.setStyleSheet( """ QPushButton {background-color: #000000; border: 0px} """)
#         manage_accounts_button.setFont(font)
#         manage_transactions_button.setFont(font)
# test = Environment()
# test.name
# test2= OfficeEnvironment()
