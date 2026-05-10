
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
    QWidget, QTableView, QFrame, QLabel, QPushButton, QTextEdit, QLineEdit,
    QSizePolicy, QHeaderView,  QApplication, QGraphicsOpacityEffect, QGridLayout, QStyledItemDelegate
)

# PySide6 Core
from PySide6.QtCore import Qt, QPropertyAnimation, QPoint, QRect, QEasingCurve, QTimer 

# PySide6 GUI
from PySide6.QtGui import QColor, QPalette, QBrush, QRadialGradient, QFont, QPen

# Internal imports
from ..skyline import SkyLine
from ..gui.views.transaction_model import TransactionModel
from ..gui.views.accounts_view import AccountView
from ..gui.account_balance_update_form import AccountBalanceUpdateForm
from ..gui.components.form import NewTransactionEntryRequest
from ..gui.components.form import FixedExpenseUpdateRequest
from ..gui.components.form import IncomeEntryRequest
from ..gui.components.form import GoalUdateRequest
from ..gui.components.form import AllocationCreationForm
from ..gui.components.form import Form
from ..gui.views.expenseview import ExpenseView # type: ignore
# from ..gui.components.communications import Communications
from ..gui.views.cash_flow_view import CashFlowView # type: ignore
from ..gui.components.environments import OfficeEnvironment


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
    
    horizon_expanded = False
    forms_open = False

    def __init__(self, system, data_manager, controller, comm):
        super().__init__()
        
        # ===================================================================
        #                       INITIALIZE DATA STREAMS
        # ===================================================================
        
        self.system_records = system
        self.data_stream = data_manager
        self.controller = controller

        # self.transaction_ledger = self.data_stream.get_transactions()
        self.system_records.archive_opened.connect(self.display_transactions)
        
        # ===================================================================
        #                   INITIALIZE SKYLINE HEADER
        # ===================================================================
        

        self.skyline = SkyLine(self.data_stream)
        self.skyline.set_header_content()
        
        # ====================================================================
        #                           CREATE LAYOUTS
        # ====================================================================
        
        self.page_layout = QVBoxLayout()  # vertical layout for the page
        self.page_options_layout = QHBoxLayout() #  horizontal menu option layout
        self.table_of_contents_layout = QHBoxLayout() #  horizontal options layout
        self.binder_layout = QVBoxLayout() #  seperator layout
         #  page layout for the main display
        self.comm_layout = QVBoxLayout()
        self.portal_layout = QHBoxLayout()
        self.reminde_layout  = QVBoxLayout()
        self.desktop_layout=QStackedLayout()
        
        

        # ====================================================================
        #               CREATE FULL PAGE WIDGET WITH GRADIENT
        # ====================================================================

        '''THe full page layout is a horizonatl layout that holds all three componeents:
            the desktop display
            the communications panel
        '''

        self.tester = None
        self.full_page_widget = QFrame()
        self.full_page_layout = QHBoxLayout()
        self.contents_widget  = QFrame()
        self.desktop_widget = QFrame()
        self.page_binder = QFrame()
        self.forms_container = QFrame()
        self.request_form = Form()

        # self.communications = Communications(data_stream=self.data_stream)
        self.communications = comm
        self.transaction_form = NewTransactionEntryRequest()
        self.fixed_expense_form = FixedExpenseUpdateRequest()
        self.account_update_form = AccountBalanceUpdateForm()
        self.accounts_file = AccountView(self.data_stream)
        self.transaction_view = QTableView()
        self.expnseview = ExpenseView(files = self.data_stream)
        self.forecast_button_layout = QHBoxLayout()
        self.forecast_button = QPushButton("forecast")
        self.transaction_cache = self.data_stream.file_manager.display_transactions

        my_environment = OfficeEnvironment()


        
        self.full_page_widget.setLayout(self.full_page_layout)
        self.contents_widget.setLayout(self.table_of_contents_layout)
        self.desktop_widget.setLayout(self.desktop_layout)

        self.desktop_widget.setObjectName('display')
        self.desktop_widget.setMaximumWidth(1100)
        self.full_page_widget.setMaximumHeight(800)
        self.desktop_layout.addWidget(CashFlowView(self.data_stream))

   
        ## Display functons for views, buttnos, and page styling
        self.build_frame()
        self._create_transaction_view()
        self._create_account_view()
        self._create_navigation_buttons()
        self._create_content_buttons()


        

        # ====================================================================
        # ASSEMBLE LAYOUTS
        # ====================================================================


        self.portal = QFrame()  # Your green sphere location
        self.portal.setMaximumSize(20, 20)
        self.portal.setStyleSheet("QWidget {background-color: white; border: 6px dotted black; border-radius: 6px;}")
        self.portal_widget = QWidget()


        # self.communications.setStyleSheet(""" QFrame {border: 4px ridge #D1D1D1;}""")
        self.page_binder.setFrameShape(QFrame.VLine)
        self.page_binder.setFrameShadow(QFrame.Raised)
        
        self.page_binder.setLineWidth(2)
        self.page_binder.setObjectName('page_binder')
        self.binder_layout.addWidget(self.page_binder, 0)
        
        self.portal_layout.addLayout(self.comm_layout)
        self.portal_layout.addWidget(self.portal)
        self.comm_layout.addWidget(my_environment.interaction_window, 1)
        self.comm_layout.addWidget(my_environment.response_info)
        self.portal_widget.setLayout(self.portal_layout)
        
        self.full_page_layout.addWidget(self.desktop_widget,2)
        self.full_page_layout.addStretch()
        self.full_page_layout.addWidget(self.portal_widget,1)
        
        self.comm_layout.setAlignment(Qt.AlignTop )
        self.portal_layout.setAlignment(Qt.AlignLeft)
        
        self.t_form_layout = QHBoxLayout() # layout for the form
        v_form_layout = QVBoxLayout() # layout for expansion
        self.t_form_layout.setAlignment(Qt.AlignRight | Qt.AlignBottom)
        v_form_layout.addLayout(self.t_form_layout)

        self.forms_container.setLayout(v_form_layout)
        self.forms_container.setParent(self.full_page_widget)
        self.forms_container.setAttribute(Qt.WA_TransparentForMouseEvents, True)


        self.full_page_layout.setSpacing(10)
        self._apply_gradient_background()
        
        # ======================================
        # Final Page Assembly
        # ======================================
        


        # self.page_layout.addWidget(self.skyline)
        # self.page_layout.addLayout(self.page_options_layout)
        # self.page_layout.addWidget(self.full_page_widget, 1)  # allow vertical stretch
        # self.page_layout.addStretch()

        
        # Add forecast button

        # self.forecast_button.clicked.connect(self.skyline.toggle_header)
        # self.forecast_button_layout.addWidget(self.forecast_button)


        # self.page_layout.addStretch()
        
        
        
        
        self.transaction_form.request.connect(self.interpret_request)
        # self.communications.request_form_button.clicked.connect(lambda: self.set_request_form_options())
        self.desktop_widget.setObjectName('desktop')
        # self.desktop_widget.setStyleSheet("QFrame#desktop {border: 15px double grey ; border-radius 20px; margin: 2px; } ")
    
    def build_frame(self):
        self.setLayout(self.page_layout)
        self.page_layout.addWidget(self.skyline)
        self.page_layout.addLayout(self.page_options_layout)
        self.page_layout.addWidget(self.full_page_widget, 1)  # allow vertical stretch
        self.page_layout.addStretch()
        self.page_layout.addLayout(self.forecast_button_layout)


    
    def position_form(self):    
        full_width = self.full_page_widget.width()
        full_height = self.full_page_widget.height()
  
        form_x = full_width  -850
        form_y = full_height  -400
        
        self.forms_container.move(form_x, form_y)

        
    
    def interpret_request(self, message = None):
        print("You have connected to the message.....")
        if message:
            self.data_stream.process_pattern(message)


    def _create_transaction_view(self):
        """Create and configure the transaction table view."""
        

        
        self.model = TransactionModel(self.transaction_cache)
        font = QFont()

        self.transaction_view.setModel(self.model)
        self.transaction_view.setAlternatingRowColors(False)
    
        self.transaction_view.setStyleSheet("""
            QTableView {
                                            background: #0f0f0f;
                gridline-color: transparent;
                color: transparent;
                font-weight: bold;
                margin: 5px;
                padding: 20px;
                font-size: 18pt;
                                            
            }
                                            QTableView::item ( border: none;)
           
                                            QTableView::viewport { background: transparent; }
        """)


        header = self.transaction_view.horizontalHeader()
        font.setPointSize(14)  # Set desired font size
        font.setBold(True)     # Optional: make it bold
        header.setFont(font)
        fixed_height = 60  

        self.transaction_view.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.transaction_view.verticalHeader().setDefaultSectionSize(fixed_height)
        self.transaction_view.viewport().setStyleSheet("border: none;")
        self.transaction_view.setItemDelegate(TransactionDelegate(self.transaction_view))
        header.setVisible(False)
        self.desktop_layout.addWidget(self.transaction_view)
        self.transaction_view.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        
        scrollbar = self.transaction_view.verticalScrollBar()
        scrollbar.valueChanged.connect(self.check_scroll_position)

    def check_scroll_position(self, value):
        sb = self.transaction_view.verticalScrollBar()
        last = self.data_stream.file_manager.get_last_transaction_date() 
        if value == sb.maximum(): 
            if self.data_stream.file_manager.file_cabinet.transactions_folder.get('end_of_data'):
                return
            
            self.data_stream.file_manager.update_display_data()
            self.display_transactions(is_open = True)


    def _create_account_view(self):
        """Create the account view and add to desktop layout."""
        
        v_layout = QVBoxLayout()
        h_layout = QHBoxLayout()
        push_widget = QWidget()
        final_widget = QWidget()
        # self.accounts_file.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        push_widget.setLayout(h_layout)
        h_layout.addWidget(self.accounts_file)
        v_layout.addWidget(self.contents_widget)
        v_layout.addWidget(push_widget)
        final_widget.setLayout(v_layout)
        self.desktop_layout.addWidget(final_widget)



    def _create_navigation_buttons(self):
        """Create navigation buttons for switching between views."""
        # Create font for buttons
        font = QFont()
        font.setFamily("Proxima Nova")
        font.setPointSize(20)
        font.setBold(True)
        font.setItalic(True)
        
        button_style = """
            QPushButton {
                border: 0px;
                background: transparecontent_buttons_layoutnt;
                color: #4682b4;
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

        self.animation_button = QPushButton("Transaction Form")
        self.animation_button.setFont(font)
        self.animation_button.setStyleSheet(button_style)
        self.animation_button.clicked.connect(
           lambda : self.request(NewTransactionEntryRequest)
        )


        self.expense_button = QPushButton("Expenses")
        self.expense_button.setFont(font)
        self.expense_button.setStyleSheet(button_style)
        self.expense_button.clicked.connect(
        lambda : self.desktop_layout.setCurrentIndex(2)
        )

        # Add to layout
        self.page_options_layout.setContentsMargins(5, 5, 5, 5)
        self.page_options_layout.addWidget(self.transaction_display_button)
        self.page_options_layout.addWidget(self.account_display_button)
        self.page_options_layout.addWidget(self.expense_button)

        self.page_options_layout.addStretch()
        self.page_options_layout.setContentsMargins(5, 5, 5, 5)
        self.page_options_layout.setSpacing(25)

    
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
        
        self.content_buttons['asset_content_button'].clicked.connect(
            lambda: self.accounts_file.accounts_stack.setCurrentIndex(0)
        )
        self.content_buttons['liability_content_button'].clicked.connect(
            lambda: self.accounts_file.accounts_stack.setCurrentIndex(1)
        )
    
        self.content_buttons['update_balances_button'].clicked.connect(
            lambda: self.accounts_file.accounts_stack.setCurrentIndex(2)
        )


    def set_request_form_options(self):
        from PySide6.QtWidgets import QMenu
        pos = self.communications.request_form_button.mapToGlobal(QPoint(0, self.communications.request_form_button.height()))
        
        self.menu = QMenu(self)
        # self.update_accounts = self.menu.addAction("Account Balance Form")
        # self.update_accounts.triggered.connect(lambda : self.request(AccountBalanceUpdateForm))
        self.enter_transactions = self.menu.addAction('Transaction Form')
        self.enter_transactions.triggered.connect(lambda : self.request(NewTransactionEntryRequest))
        self.add_incomes = self.menu.addAction('Income Form')
        self.add_incomes.triggered.connect(lambda : self.request(IncomeEntryRequest))
        self.add_expenses = self.menu.addAction('Expense Form')
        self.add_expenses.triggered.connect(lambda : self.request(FixedExpenseUpdateRequest))
        self.add_allocationns = self.menu.addAction('Allocation Form')
        self.add_allocationns.triggered.connect(lambda : self.request(AllocationCreationForm))
        self.update_goal = self.menu.addAction('Goal Form')

        self.menu.move(pos)
        self.menu.show()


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

    
    def display_transactions(self, is_open):
        """
        Display all transactions in the table view.

        Parameters
        ----------
        is_open : bool
            Signal indicating if file is loaded
        """
        if is_open:
            self.transaction_cache = self.data_stream.file_manager.display_transactions
            self.model.rows = self.transaction_cache
            self.model.layoutChanged.emit()




    def close_form(self):
        self.full_width = self.transaction_form.sizeHint().width() ## full height of the horizon fram
        self.full_height = self.transaction_form.sizeHint().height() 

        self.animation = QPropertyAnimation(self.transaction_form, b"geometry")
        self.animation.setDuration(1200)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        self.animation.stop()
        current_geometry = self.transaction_form.geometry()
        start_geometry = current_geometry
        end_geometry = QRect(current_geometry.x(), current_geometry.y(), 
                            0 , 0)
        self.animation.setStartValue(start_geometry)
        self.animation.setEndValue(end_geometry)
        self.animation.start()
        self.forms_open = not self.forms_open

    def request(self, form_class):


        if hasattr(self, 'tester') and self.tester:
            
            self.tester.deleteLater()

        self.tester = form_class()
        
        self.t_form_layout.addWidget(self.tester)
        self.tester.request.connect(self.data_stream.receive)
        self.forms_container.setGeometry(0,0,0,0)

    
    # Wait a moment for it to render, THEN position it
        QTimer.singleShot(10, lambda: self.position_form())

        if not self.forms_open:
            QTimer.singleShot(10, self.fade_in)
        
        else:
            self.close_form()

        

    def fade_in(self, duration=200): 
        from PySide6.QtCore import QSequentialAnimationGroup, QSize
        effect = QGraphicsOpacityEffect(self.forms_container) 
        self.forms_container.setGraphicsEffect(effect) 
        anim = QPropertyAnimation(effect, b"opacity") 
        anim.setDuration(duration) 
        anim.setStartValue(0) 
        anim.setEndValue(1) 

        self.anim_group = QSequentialAnimationGroup()
        self.anim_group.addAnimation(anim)

        # Add a second animation to resize the widget
        resize_animation = QPropertyAnimation(self.forms_container, b"size")
        resize_animation.setEndValue(QSize(600, 400))
        resize_animation.setDuration(700)
        self.anim_group.addAnimation(resize_animation)

        self.anim_group.start()
        self.forms_container._fade_anim = anim # keep reference
        self.forms_container.setAttribute(Qt.WA_TransparentForMouseEvents, False)

        self.forms_open = not self.forms_open

    def fade_out(self, duration = 400):
        effect = QGraphicsOpacityEffect(self.forms_container) 
        self.forms_container.setGraphicsEffect(effect) 
        anim = QPropertyAnimation(effect, b"opacity") 
        anim.setDuration(duration) 
        anim.setStartValue(1) 
        anim.setEndValue(0) 
        # anim.start() 
        # self.forms_container._fade_anim = anim # keep reference

        from PySide6.QtCore import QSequentialAnimationGroup, QSize

        self.anim_group = QSequentialAnimationGroup()
        self.anim_group.addAnimation(anim)

        resize_animation = QPropertyAnimation(self.forms_container, b"size")
        resize_animation.setEndValue(QSize(0, 0))
        resize_animation.setDuration(400)
        self.anim_group.addAnimation(resize_animation)


        self.anim_group.start()
        self.forms_container._fade_anim = anim # keep reference
        self.forms_container.setAttribute(Qt.WA_TransparentForMouseEvents, True)

        self.forms_open = not self.forms_open
        
        
    # def fade_out(self, duration=400):
    #     from PySide6.QtCore import QSequentialAnimationGroup
    #     # Reuse the same opacity effect if it exists
    #     effect = self.forms_container.graphicsEffect()
    #     if effect is None:
    #         effect = QGraphicsOpacityEffect(self.forms_container)
    #         self.forms_container.setGraphicsEffect(effect)

    #     fade = QPropertyAnimation(effect, b"opacity")
    #     fade.setDuration(duration)
    #     fade.setStartValue(1)
    #     fade.setEndValue(0)

    #     shrink = QPropertyAnimation(self.forms_container, b"maximumSize")
    #     shrink.setDuration(duration)
    #     shrink.setEndValue(QSize(0, 0))

    #     group = QSequentialAnimationGroup()
    #     group.addAnimation(fade)
    #     group.addAnimation(shrink)

        # def cleanup():
        #     # delete the form inside the container
        #     layout = self.forms_container.layout()
        #     if layout.count():
        #         w = layout.takeAt(0).widget()
        #         w.deleteLater()

        #     # reset container size for next open
        #     self.forms_container.setMaximumSize(QSize(16777215, 16777215))

        # group.finished.connect(cleanup)
        # group.start()

        # self.anim_group = group
        # self.forms_open = False


    def overview(self):
        overview_layout = QVBoxLayout()
        overview_grid = QGridLayout()


        overview_layout.addLayout(overview_grid)
        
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
# class CommunicationsPortal:
#     def __init__(self):
#         self.current_form = None
#         self.portal_position = QWidget()  # Your green sphere location
        
#     def transmit_form(self, form):
#         """Materialize a new form from the portal"""
#         if self.current_form:
#             self.recall_form(self.current_form)  # Animate back, delete
        
#         self.current_form = form
#         form.setParent(self.portal_position)
#         self.materialize_animation(form)  # Animate out from sphere
    
#     def recall_form(self, form):
#         """Return form to the ether"""
#         # Animate back to (0,0), fade out
#         # On finished: form.deleteLater()


# class TransactionDelegate(QStyledItemDelegate):
#     def paint(self, painter, option, index):
#         super().paint(painter, option, index)
#         painter.setPen(QPen(QColor("#000000"), 1, Qt.DotLine))
#         painter.drawLine(option.rect.bottomLeft(), option.rect.bottomRight())

class TransactionDelegate(QStyledItemDelegate):
    def paint(self, painter, option, index):
        row = index.model().rows[index.row()]
        if row["type"] == "header":
            painter.fillRect(option.rect, QColor("#000000"))
        else:
            painter.fillRect(option.rect, QColor("#0f0f0f"))
        
        super().paint(painter, option, index)
        
        # keep your dotted line or remove it
        # painter.setPen(QPen(QColor("#000000"), 1, Qt.DotLine))
        # painter.drawLine(option.rect.bottomLeft(), option.rect.bottomRight())
        # painter.setPen(QPen(QColor("#000000"), 1, Qt.DotLine))
        # painter.drawLine(option.rect.bottomLeft(), option.rect.bottomRight())