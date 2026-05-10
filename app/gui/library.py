

import os

from PySide6.QtWidgets import (QVBoxLayout, QSpacerItem, QHBoxLayout, QWidget, QStackedLayout, QPushButton, QLabel, QStyledItemDelegate,
                                QListWidget, QCheckBox, QFrame, QSizePolicy, QScrollArea, QFormLayout, QTableView, QHeaderView, QGraphicsOpacityEffect)
from PySide6.QtCore import(QSettings, Qt, QEasingCurve, QPropertyAnimation, Signal, QRect, QTimer, QPoint )
from PySide6.QtGui import (QFont, QColor)

""" Custom Imports"""

from ..skyline import SkyLine

from ..gui.components.form import (NewTransactionEntryRequest, FixedExpenseUpdateRequest, IncomeEntryRequest,
                                    GoalUdateRequest, AllocationCreationForm, Form )

from ..gui.account_balance_update_form import AccountBalanceUpdateForm
from ..gui.components.communications import Communications
from ..gui.views.expenseview import ExpenseView
from ..gui.components.activity import ActivityWindow
from ..gui.views.cash_flow_view import CashFlowView 
from ..gui.views.transaction_model import TransactionModel
from ..gui.views.accounts_view import AccountView
from ..accounting import queries as query
from ..accounting import computations as comp
from .components.environments import LibraryEnvironment

from .graphs.budget_performance import (FixedCategoryGraph, GoalProgress, Spending )


class Library(QWidget):
    """
    Library serves as the central data access, storage, and display page. The full ledger is vieable,
    incomes, expenses, and all other file access.

    Forms are also availbe in the library for manual form entry or mass updates.  

    Parameters
    ---------
        QWidget (Qt widget class) :  Page widget

    Attributes
    ---------
        files_loaded (signal) :  Qt signal used to refreh page data.
        horizon_expanded (bool) : A boolean signal for the notificaation panel.

    Notes
    -----
    - File access is global, bu the library candisplay mass amounts of data and reports
    - Comm capability is limited in the library
    - Do not change or edit views, as they are specificllyl loaded to handle the database
        
    """

    files_loaded = Signal(bool)
    horizon_expanded = True # Track the state of the horizon panel for animation
    selections_expanded = False
    card_clicked = Signal()

    def __init__(self, system, data_stream, controller, comm):

        """
        Initialize Library Class notes for page set up

        Attributes
        ---------
        system_records (class) :
            central sytem controller for navigation, preferene settings, and updates
        data_stream (class) :
            centralized routing module mainly for Accounting and Budgeting.
        controller (dict) :
            page dictionary containing the page classes for remote access
        comm (Qwidget class) :
            commuication portal for requests and respnses.
        skyline (Qwidget class) : 
            global header widget containing user input, notifications, balance information.
        file cabinet (ledger class) :
            subclass of the ledger class for data storage.

        See Also
        -------
        Office : QWidget page class for analytics
        LivingRoom :QWidget page class for overview and other access
        
        """

        super().__init__()



        ## ((((((((((((((((((((((((((   INITIALIZATION AND SYSTEM ACCESS    ))))))))))))))))))))))))))



        self.system_records = system   # system module for gui updates and global functions 
        self.data_stream = data_stream   # data manager for all data access and management across the application
        self.file_cabinet = self.data_stream.file_manager.file_cabinet

        self.skyline = SkyLine(data_stream)
        # self.comm = Communications(data_stream=self.data_stream)   # communications component for handling interactions and messages across the application          

        self.skyline.set_header_content()

        income = self.data_stream.request_total_incomes()
        expense = self.data_stream.request_total_expenses()
        self.transaction_cache = self.data_stream.file_manager.display_transactions
        


        # (((((((((((((((((((((     LAYOUT AND WIDGET INTANTIATION    )))))))))))))))))))))

        
        # ----- Layouts -----
#
        self.ledger_options_layout = QVBoxLayout()
        self.seciont_index = QStackedLayout()
        # layout for the entire page
        self.page_layout = QVBoxLayout() 

        # layout for the full page widget for horizonatl organization
        self.full_horzontal_layout = QHBoxLayout()

        # vertical for the disaply area only
        self.file_area_layout = QVBoxLayout()

        # horizontal layout for display and additional content
        self.horizontal_dispay_content = QHBoxLayout()

        # layout for the ledger pages
        self.account_options_layout = QHBoxLayout()

        # layout for the main desktop display stack
        self.desktop_layout = QStackedLayout()

        # ## UNCERTAIN might be for the forms
        # self.tester = QVBoxLayout()

        # uncertain
        self.v_layout = QVBoxLayout() 

        # layout for the form and option buttons in the side panel. 
        self.side_panel_layout = QVBoxLayout() 

        # layout for the forecast button
        self.forecast_button_layout = QHBoxLayout() 

        # simpole text : button form layout for file selections
        self.file_options_layout = QFormLayout() 
        
        # pending layout
        self.library_stack = QStackedLayout()
        
        # layout for the form
        self.form_pocket = QHBoxLayout() 
        
        # layout for expansion
        form_expansion_layout = QVBoxLayout() 
        
        self.response_layout= QHBoxLayout()
        self.entry_layout = QHBoxLayout()

        # ------------- Widgets --------------


        # dynamic form widget 
        self.create_form = None

        # central widget to hold the horizonal layout
        self.full_page_widget = QFrame()

        # # possibly a widget for page options, to be replaced by options 
        # self.contents_widget  = QFrame()

        # full ledger display
        self.desktop_widget = QFrame()

        # a seperator
        self.page_binder = QFrame()

        # a containor to hold the form widgets when loaded used for aniimation
        self.forms_container = QFrame()
        
        # library version of teh contents frame, I think
        self.file_options_frame = QFrame()

        # a container for file display, under review
        self.file_bookshelf = QListWidget()

        self.library_frame = QFrame()

        self.main_frame = QFrame()

        self.selection_menu = QFrame()
        self.selection_layout = QVBoxLayout()
        # frame for the full monthly bills ?? 
        # the following I think are not for this page
        self.obligation_frame = QFrame()
        self.obligation_signal = QFrame()
        self.reminder_widget = QWidget()
        self.goal_update_card = QFrame()
        self.overview_widget = QFrame()
        
    

        # ----- Custom Widgets -----


        ## Base form class and funcitnoality
        self.request_form = Form()

        ## tier or stacked bar graph for income/expenses                          
        self.budget_performance = FixedCategoryGraph(income, expense)

         ## pie chart for spending expenses  
        self.spending = Spending() 

        ## progerss bar towards savings goal
        self.progress_bar = GoalProgress(data = self.data_stream)

        ## updateable scroll area bro general information    
        self.activity = ActivityWindow(data = self.data_stream)

        ## main communication channel 
        # self.communications = Communications(data_stream=self.data_stream)  
        self.communications = comm

        ## entry forms 
        self.transaction_form = NewTransactionEntryRequest()    
        self.fixed_expense_form = FixedExpenseUpdateRequest()  
        self.account_update_form = AccountBalanceUpdateForm()   
        
        ## views
        self.accounts_file = AccountView(self.data_stream)
        self.transaction_view = QTableView()
        self.expnseview = ExpenseView(files = self.data_stream)
        self.lib_env = LibraryEnvironment()

        self.entry = self.lib_env.interaction_window
        self.response = self.lib_env.response_info
        self.response.setObjectName("library_repsonse")
        self.entry.setStyleSheet("QLineEdit {font-size: 20px; background-color: #0f0f0f; border: 3px outset #0d1f3c; border-radius: 3px}")
        self.response.setStyleSheet("""
        QTextBrowser#library_repsonse " {
                                    border-top: 4px solid #1a03b7;
            background: transparent;
            color: #b1daff;
            font-family: 'Cabin';
            font-size: 24px;
            border: none;
            padding: 15px;
                                    letter-spacing: 1px;
        }
    """)
        self.response.viewport().setStyleSheet("""
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 #2d2222,
        stop:1 #0f0f0f
    );
""")
        # self.response.setMaximumHeight(350)
        self.response.setMaximumWidth(250)
        self.entry.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        # self.entry.setMaximumHeight(200)

        self.ledger_container = QFrame()
        self.ledger_area = QVBoxLayout()
        self.align_layout = QVBoxLayout()

        self.general_ledger = LedgerCard(1, 'generalledger', 'General Ledger', {"Transaction Activity": "View, Edit, or manage all of your account transactions",
                                                    "Notes:":"Go to the subsidary ledger for double enttry."})
        
        self.subsidary_ledger = LedgerCard(2, 'subsidaryledgerledger', 'Subsidary Ledger', {"Payment Tracking": "Track and review detailed purchases or payments.",
                                                                                            "Notes": "Add some important notes professionally."})

        self.settings = LedgerCard(3, 'systemsettings', 'System Settings', {"System Control": "Set default recurrence, bill and income settins, reminders, etc..",
                                                                                            "Notes": "See preferences for user controls."})

        self.preferences = LedgerCard(4, 'userpreferences', 'User Settings', {"Preferences": "For user preferred and account settings, themes, and more.",
                                                                                            "Notes": "Account Settings."})
        self.general_ledger.setStyleSheet("QFrame { border: 2px solid steelblue; background-color: transparent;}")
        self.subsidary_ledger.setStyleSheet("QFrame { border: 2px solid steelblue; background-color: transparent;}")

        self.settings.setStyleSheet("QFrame { border: 2px solid steelblue; background-color: transparent;}")
        self.preferences.setStyleSheet("QFrame { border: 2px solid steelblue; background-color: transparent;}")
        self.file_options = ['Main', 'Ledger', 'Reports', 'User Files', 'Preferences', 'App Settings', 'Help', 'Forms']
        self.panel_buttons = [QPushButton("\u27A4"), QPushButton("\u27A4"), QPushButton("\u27A4"), QPushButton("\u27A4"),QPushButton("\u27A4"), QPushButton("\u27A4"), QPushButton("\u27A4"), QPushButton("\u27A4")]# ➤
        # self.library_frame.setMaximumHeight(600)

        self.placeholder = QLabel("No transactions yet", self.transaction_view)
        self.placeholder.setAlignment(Qt.AlignCenter)
        self.placeholder.hide()
        
        # ----- final widget assembly -------

        self.panel = QFrame()

        # self.full_page_widget.setLayout(self.full_page_layout)
        self.file_options_frame.setLayout(self.file_options_layout)  ## contains the form with lable: buttons
        
        self.panel.setLayout(self.side_panel_layout)  ##  the left panel frame, sets the vertical layout
        
        self.desktop_widget.setLayout(self.desktop_layout)  ## the ledger display
        
        self.library_frame.setLayout(self.library_stack)    ### main sections of the library, includees the ledger
        
        self.main_frame.setLayout(self.file_area_layout)   ## a vertical layout for the descktyp area which may not be needed.
        
        self.selection_menu.setLayout(self.selection_layout)
        

    
        self.desktop_widget.setObjectName('display')
        self.file_options_frame.setObjectName('options_frame')


        self.page_layout.addWidget(self.skyline)
        
        self.option_styles = self.style_panel_options()
        self.design_layout_blueprint()
        self.build_sturcture()
        self._create_account_view()
        self._create_transaction_view()
        view = CashFlowView(self.data_stream)
        self.desktop_layout.addWidget(view)
        self.add_cash_flow()
        # self.set_panel_button_style()
        # self.set_panel_options()
        self.create_content_buttons()
        # self.create_ledger_content_options()



        self.menu_point = None
        for (option, button) in zip(self.file_options, self.panel_buttons):
            if option == 'Forms':
                self.menu_point = button
        
        # for i, word in enumerate(self.file_options, start = 0):
        #     if word == 'Forms':
        #         self.option_styles[i].mouseDoubleClickEvent(self.label_clicked)


        print(f"Source:  {self}   __init__  ")
        print("checking button lists")
        print(self.file_options)
        print(self.panel_buttons)
        # self.set_request_form_options()



        self.forms_container.setLayout(form_expansion_layout)

        # self.forms_container.setParent(self.full_page_widget)
        self.forms_container.setAttribute(Qt.WA_TransparentForMouseEvents, True)
        self.form_pocket.setAlignment(Qt.AlignRight | Qt.AlignBottom)
        form_expansion_layout.addLayout(self.form_pocket)


        
        self.transaction_form.request.connect(self.interpret_request)
        self.desktop_widget.setObjectName('desktop')
        self.horizontal_dispay_content.setContentsMargins(10, 10, 10, 10)
     


        self.file_options_frame.setStyleSheet(""" QFrame#options_frame { background: radial-gradient(#ff9a9e, #fad0c4);
        border-top: 5px outset #d3a1c0; border-right: 2px ridge #d3a1c0; border-left: 2px ridge #d3a1c0; border-bottom: 1px outset #d3a1c0; border-radius: 6px;
        padding: 10px;
        margin-left: 8px;
                                              margin-right: 2px;

                                              }""")  
        

          
        # self.ledger = self.system_records.ledger
        forecast_button_layout = QHBoxLayout() # layout for the forecast buttons in panel
        forecast_button = QPushButton("forecast")
        forecast_button_layout.addWidget(forecast_button)
        
        # self.page_layout.addLayout(forecast_button_layout)
        button_layout = QHBoxLayout()
        load_button = QPushButton("Load Files")
        
        button_layout.addWidget(load_button)
        # self.page_layout.addLayout(button_layout)



        # Autoload checkbox
        self.autoload_checkbox = QCheckBox("Autoload selected file on startup")

        
        self.full_horzontal_layout.setAlignment(Qt.AlignLeft)
        forecast_button.clicked.connect(self.skyline.toggle_header)
        self.general_ledger.card_clicked.connect(self.go_to_section)

        # self.library_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        # self.setMaximumHeight(980)
  

        print(f"library frame size hint: {self.library_frame.sizeHint()}")
        print(f"desktop widget size hint:  {self.desktop_widget.sizeHint()}")
        print(f"full page size hint:  {self.full_page_widget.sizeHint()}")
        print(f"ledger widget size hint:  {self.ledger_container.sizeHint()}")
        print(f"accounts view size hint:  {self.accounts_file.sizeHint()}")
        print(f"transaction view size hint:  {self.transaction_view.sizeHint()}")
        print(f"cash flow size hint:  {view.sizeHint()}")
        print(f"ledger cards size hint:  {self.general_ledger.sizeHint()}")

    def design_layout_blueprint(self):
        self.setLayout(self.page_layout)    
        self.page_layout.addLayout(self.full_horzontal_layout,2) ## first layout thlenght wide distribution
        self.page_layout.addLayout(self.entry_layout)
        
        # self.full_horzontal_layout.addLayout(self.file_area_layout,3) ## this addds a vertical pace after the panel
        self.file_area_layout.addLayout(self.horizontal_dispay_content,2) # provides isolated horizontal layotout within the vertical space
        # self.file_area_layout.addLayout(self.response_layout,2)
        
        # self.page_layout.addStretch()
        self.ledger_area.addLayout(self.align_layout) # for vertical alignment of labels


    def build_sturcture(self):

        no_subsidary_label = QLabel("No subsidary information yet.")
        no_file_data  = QLabel("Thres no file system set up yet.")
        no_system_data = QLabel("No System options are set up.")
        no_user_data = QLabel("There are no user preferences.")
        
        no_subsidary_label.setStyleSheet("background-color: #0f0f0f; color: #d1d1d1; font-size: 24px; font-family: 'Nexa';")
        no_file_data.setStyleSheet("background-color: #0f0f0f; color: #d1d1d1; font-size: 24px; font-family: 'Nexa';")
        no_system_data.setStyleSheet("background-color: #0f0f0f; color: #d1d1d1; font-size: 24px; font-family: 'Nexa';")
        no_user_data.setStyleSheet("background-color: #0f0f0f; color: #d1d1d1; font-size: 24px; font-family: 'Nexa';")

        self.library_section_container = QWidget()
        self.library_sections = QVBoxLayout()
        self.section_rows = QHBoxLayout()
        self.section_two_rows = QHBoxLayout()


        self.library_sections.addLayout(self.section_rows)
        self.library_sections.addLayout(self.section_two_rows)
        self.library_section_container.setLayout(self.library_sections)

        # sets the main page section options 
        self.section_rows.addWidget(self.general_ledger)
        self.section_rows.addWidget(self.subsidary_ledger)
        self.section_two_rows.addWidget(self.settings)
        self.section_two_rows.addWidget(self.preferences)

        self.ledger_container.setLayout(self.ledger_area) # creates a container for teh full ledger optoins and display
        
        # self.ledger_area.addLayout(self.ledger_options_layout)9
        self.ledger_area.addWidget(self.desktop_widget, 1)
        # self.align_layout.setAlignment(Qt.AlignTop)
        # self.side_panel_layout.addWidget(self.file_options_frame, 1)
        self.horizontal_dispay_content.addWidget(self.library_frame, 2)
        self.response_layout.addWidget(self.response)
        
        # self.library_stack.addWidget(self.library_section_container)
        self.library_stack.addWidget(self.ledger_container)
        self.library_stack.addWidget(no_subsidary_label)
        self.library_stack.addWidget(no_file_data)
        self.library_stack.addWidget(no_system_data)
        self.library_stack.addWidget(no_user_data)
        
        self.full_horzontal_layout.addWidget(self.panel)  ## add the side panel as a doorway first
        self.full_horzontal_layout.addWidget(self.main_frame,3)
        self.full_horzontal_layout.addWidget(self.response)
        self.full_horzontal_layout.setAlignment(Qt.AlignLeft)
        
        self.entry_layout.addStretch()
        self.entry_layout.addWidget(self.entry)
        self.entry_layout.addStretch()

        # self.selection_menu.setMaximumWidth(150)
        self.entry_layout.setAlignment(Qt.AlignCenter | Qt.AlignCenter)   
        self.side_panel_layout.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self.side_panel_layout.setSpacing(15)

    def add_cash_flow(self):
        self.desktop_layout.addWidget(CashFlowView(self.data_stream))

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
        header.setVisible(False)
        font.setBold(True) 
        font.setPointSize(14) 
        header.setFont(font)
        fixed_height = 60  

        self.transaction_view.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.transaction_view.verticalHeader().setDefaultSectionSize(fixed_height)
        self.transaction_view.viewport().setStyleSheet("border: none;")
        self.transaction_view.setItemDelegate(TransactionDelegate(self.transaction_view))
        self.transaction_view.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        scrollbar = self.transaction_view.verticalScrollBar()
        scrollbar.valueChanged.connect(self.check_scroll_position)
        
        self.desktop_layout.addWidget(self.transaction_view)
       
    def go_to_section(self, index: int):
        self.library_stack.setCurrentIndex(index)


    def _create_account_view(self):
        """Create the account view and add to desktop layout."""
        
        v_layout = QVBoxLayout()
        h_layout = QHBoxLayout()
        push_widget = QWidget()


        push_widget.setLayout(h_layout)
 
        h_layout.addWidget(self.accounts_file)
        v_layout.addLayout(self.account_options_layout)
        v_layout.addWidget(push_widget)

        self.desktop_layout.addWidget(self.accounts_file)
        # accounts_scroll.setMinimumHeight(400)
        print()
        # print(f"scroll area size hint:  {accounts_scroll.sizeHint()}")
        print()
        self.accounts_file.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        # print(f"final widget hint:  {final_widget.sizeHint()}")
    # def create_ledger_option_buttons(self):
    #     """Create navigation buttons for switching between views."""
    #     # Create font for buttons
    #     font = QFont()
    #     font.setFamily("Public Sans")
    #     font.setPointSize(16)
    #     font.setBold(True)
    #     font.setItalic(True)
        
    #     button_style = """
    #         QPushButton {
    #             border: 0px;
    #             background: transparent;
    #             color: #4682b4;
    #         }
    #     """
        
    #     # Transaction display button
    #     self.transaction_display_button = QPushButton("Transactions")
    #     self.transaction_display_button.setFont(font)
    #     self.transaction_display_button.setStyleSheet(button_style)
    #     self.transaction_display_button.clicked.connect(
    #         lambda: self.desktop_layout.setCurrentIndex(0)
    #     )
    #     self.transaction_display_button.setMinimumWidth(150)
    #     self.transaction_display_button.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
    #     # Account display button
    #     self.account_display_button = QPushButton("Accounts")
    #     self.account_display_button.setFont(font)
    #     self.account_display_button.setStyleSheet(button_style)
    #     self.account_display_button.clicked.connect(
    #         lambda: self.desktop_layout.setCurrentIndex(1)
    #     )
    #     self.account_display_button.setMinimumWidth(150)
    #     self.account_display_button.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)

    #     self.cash_flow_button = QPushButton("Cash Flow")
    #     self.cash_flow_button.setFont(font)
    #     self.cash_flow_button.setStyleSheet(button_style)
    #     self.cash_flow_button.clicked.connect(
    #     lambda : self.desktop_layout.setCurrentIndex(2)
    #     )
    #     self.cash_flow_button.setMinimumWidth(150)
    #     self.cash_flow_button.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)

    #     self.selection_layout.addWidget(self.transaction_display_button)
    #     self.selection_layout.addWidget(self.account_display_button)
    #     self.selection_layout.addWidget(self.cash_flow_button)
    #     self.selection_layout.setAlignment(Qt.AlignLeft)
    #     self.cash_flow_button.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Minimum)

    #     self.selection_layout.addStretch()




    def set_panel_options(self):
        for i, option in enumerate(self.option_styles, start = 0):
            option = option
            index = i
            match = self.panel_buttons[index]
            match.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)

            self.file_options_layout.addRow(option, match )

            match.clicked.connect(
            lambda: self.library_stack.setCurrentIndex(i)
        )
    
    def explore_files(self, index):
        self.library_stack.setCurrentIndex(index)
        self.toggle_header()


    def style_panel_options(self):
        styled_options = []
        font = QFont()
        font.setFamily("Inter")
        font.setPointSize(22)
        font.setBold(True)
        font.setItalic(True)

        for option in self.file_options:
            label = QLabel(option)
            label.setStyleSheet("""
        QLabel { color: white;
                                font-size: 22px;
                                font-weight: bold;
                                font-family: Arial;}""")
            label.setFont(font)
            styled_options.append(label)
        return styled_options
    
    def create_content_buttons(self):
        """Create table of contents buttons for account categories."""
        # Create font
        sectin_font = QFont()
        sectin_font.setFamily("Nexa")
        sectin_font.setPointSize(16)
        sectin_font.setBold(True)
        sectin_font.setItalic(False)

        sub_sectin_font = QFont()
        sub_sectin_font.setFamily("Nexa")
        sub_sectin_font.setPointSize(14)
        sub_sectin_font.setBold(False)
        sub_sectin_font.setItalic(False)

        header_font = QFont()
        header_font.setFamily("Nexa")
        header_font.setPointSize(18)
        header_font.setBold(True)
        header_font.setItalic(False)

        button_style = """
            QPushButton {
                border-left: 2px ridge white;
                border-right: 0px;
                border-bottom: 0px;
                border-top: 0px;
                background-color: transparent;
                color: #25211;
                padding-left: 10px;
    
            }
        """

        sub_button_style = """
            QPushButton {
                border: 10px;
                background-color:transparent;
                color: #3f3f3b;
                padding-left: 15px;

            }
        """

        label_style= """
            QLabel { 
            border: 0px;
            background-color: transparent;
            color: "steelblue";
            }"""
        

        home_button = QPushButton("Home")
        home_button.setStyleSheet(button_style)
        home_button.setFont(header_font)
        headers = {"files": QLabel("Files"), "settings": QLabel("Settings"), }
        # Create buttons dictionary
        self.section_content_buttnos = {
            'general_ledger': QPushButton("General Ledger"),
            'subsidary_ledger': QPushButton('Subsidary Ledger'),
             'file_options': QPushButton('Archive'),
            'system_settings': QPushButton('App Settings'),
            'user_preferences': QPushButton('Preferences')    
        }

        self.sub_sections = {
            'transaction_content': QPushButton("Accounts"),
            'account_content': QPushButton('Transactions'),
             'cash_flow_content': QPushButton('Cash Flow'),
            'budgeting_content': QPushButton('Budgeting'),
            "reports_content" : QPushButton('Reports'),
            "transactional_history": QPushButton("Transaction Archive"),
            "trial_balance": QPushButton("Debits and Credits")
              
        }

        section_map = {"general_ledger": ["transaction_content", "account_content", "cashflow_content", "budgeting_content"],
                       "subsidaary_ledger": ["trial_balance"],
                       "file_options": ["reports_content", "transactional_history"],
                       "system_settings": [], "user_preferences": []}
        
        header_map = {"files": ["general_ledger", "subsidary_ledger", "file_options"],
                       "settings": ["system_settings", "user_preferences"]}

        self.side_panel_layout.addWidget(headers["files"])
        self.side_panel_layout.setAlignment(headers["files"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.section_content_buttnos["general_ledger"])
        self.side_panel_layout.setAlignment(self.section_content_buttnos["general_ledger"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.sub_sections["transaction_content"])
        self.side_panel_layout.setAlignment(self.sub_sections["transaction_content"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.sub_sections["account_content"])
        self.side_panel_layout.setAlignment(self.sub_sections["account_content"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.sub_sections["cash_flow_content"])
        self.side_panel_layout.setAlignment(self.sub_sections["cash_flow_content"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.sub_sections["budgeting_content"])
        self.side_panel_layout.setAlignment(self.sub_sections["budgeting_content"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.section_content_buttnos["subsidary_ledger"])
        self.side_panel_layout.setAlignment(self.section_content_buttnos["subsidary_ledger"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.sub_sections["trial_balance"])
        self.side_panel_layout.setAlignment(self.sub_sections["trial_balance"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.section_content_buttnos["file_options"])
        self.side_panel_layout.setAlignment(self.section_content_buttnos["file_options"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.sub_sections["transactional_history"])
        self.side_panel_layout.setAlignment(self.sub_sections["transactional_history"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.sub_sections["reports_content"])
        self.side_panel_layout.setAlignment(self.sub_sections["reports_content"], Qt.AlignLeft)

        self.side_panel_layout.addWidget(headers["settings"])
        self.side_panel_layout.setAlignment(headers["settings"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.section_content_buttnos["system_settings"])
        self.side_panel_layout.setAlignment(self.section_content_buttnos["system_settings"], Qt.AlignLeft)
        self.side_panel_layout.addWidget(self.section_content_buttnos["user_preferences"])
        self.side_panel_layout.setAlignment(self.section_content_buttnos["user_preferences"], Qt.AlignLeft)

        # Style and add buttons
        for but in headers.values():
            but.setStyleSheet(label_style)
            but.setFont(header_font)
            but.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        for but in self.section_content_buttnos.values():
            but.setStyleSheet(button_style)
            but.setFont(sectin_font)
            but.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        for but in self.sub_sections.values():
            but.setStyleSheet(sub_button_style)
            but.setFont(sub_sectin_font)
            but.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)

        home_button.clicked.connect(
            lambda: self.library_stack.setCurrentIndex(0)
        )
        
        self.section_content_buttnos['general_ledger'].clicked.connect(
            lambda: self.library_stack.setCurrentIndex(1)
        )
        self.section_content_buttnos['subsidary_ledger'].clicked.connect(
            lambda: self.library_stack.setCurrentIndex(2)
        )
    
        self.section_content_buttnos['file_options'].clicked.connect(
            lambda: self.library_stack.setCurrentIndex(3)
        )
        self.section_content_buttnos['system_settings'].clicked.connect(
            lambda: self.library_stack.setCurrentIndex(4)
        )
        self.section_content_buttnos['user_preferences'].clicked.connect(
            lambda: self.library_stack.setCurrentIndex(5)
        )

        self.sub_sections['transaction_content'].clicked.connect(
            lambda: self.desktop_layout.setCurrentIndex(0)
        )
        self.sub_sections['account_content'].clicked.connect(
            lambda: self.desktop_layout.setCurrentIndex(1)
        )

        self.sub_sections['cash_flow_content'].clicked.connect(
            lambda: self.desktop_layout.setCurrentIndex(2)
        )
        self.sub_sections['budgeting_content'].clicked.connect(
            lambda: self.desktop_layout.setCurrentIndex(3)
        )

    # def create_ledger_content_options(self):
    #     """Create table of contents buttons for account categories."""
    #     # Create font
    #     font = QFont()
    #     font.setFamily("Cabin")
    #     font.setPointSize(18)
    #     font.setBold(True)
    #     font.setItalic(True)
        

    #     button_style = """
    #         QPushButton {
    #             border-left: 1px outset #aca0a9;
    #             border-right: 1px outset #aca0a9
    #             background-color: #0f0f0f;
    #             color: white;
    #             padding-right: 10px;
    #         }
    #     """
        
    #     # Create buttons dictionary
    #     self.ledger_content_buttons = {
    #         'accounts_content': QPushButton("Accounts"),
    #         'transactions_content': QPushButton('Transactions'),
    #          'cash_flow_button': QPushButton('Cash Flow'),
    #         'budgeting_content': QPushButton('Budgeting')
            
            
    #     }

    #     # Style and add buttons
    #     for button in self.ledger_content_buttons.values():
    #         button.setStyleSheet(button_style)
    #         button.setFont(font)
    #         self.ledger_options_layout.addWidget(button)
        
    #     self.ledger_content_buttons['accounts_content'].clicked.connect(
    #         lambda: self.desktop_layout.setCurrentIndex(0)
    #     )
    #     self.ledger_content_buttons['transactions_content'].clicked.connect(
    #         lambda: self.desktop_layout.setCurrentIndex(1)
    #     )
    
    #     self.ledger_content_buttons['cash_flow_button'].clicked.connect(
    #         lambda: self.desktop_layout.setCurrentIndex(2)
    #     )
    #     self.ledger_content_buttons['budgeting_content'].clicked.connect(
    #         lambda: self.desktop_layout.setCurrentIndex(3)
    #     )


    def set_panel_button_style(self):
        font = QFont()
        font.setFamily("Inter")
        font.setPointSize(22)
        font.setBold(True)

        for button in self.panel_buttons:
            button.setStyleSheet("""
QPushButton { background-color: #0f0f0f;
                                 border: 0px;
                                 font-size: 22px;
                                 font-weight: bold;
                                 padding-left: 10px;}""")
            button.setFont(font)
    
    def toggle_header(self):
        """
        Toggle the forecast dropdown window to show balances and updates.
        """

        self.selection_width = self.selection_menu.sizeHint().width() ## full height of the horizon frame 

        self.animation = QPropertyAnimation(self.selection_menu, b"geometry")
        self.animation.setDuration(400)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        self.animation.stop()

        current_geometry = self.selection_menu.geometry()
        
        if self.selections_expanded:
            start_geometry = current_geometry
            end_geometry = QRect(current_geometry.x(), current_geometry.y(), 
                            0, current_geometry.height() )
        else:
            start_geometry = current_geometry
            end_geometry = QRect(current_geometry.x(), current_geometry.y(), 
                            self.selection_width, current_geometry.height() )
        
        self.animation.setStartValue(start_geometry)
        self.animation.setEndValue(end_geometry)
        self.animation.start()
        self.selections_expanded = not self.selections_expanded



    def set_request_form_options(self):
        from PySide6.QtWidgets import QMenu

        pos = QPoint(self.main_frame.mapToGlobal(QPoint(0, self.communications.request_form_button.height())))
        self.menu = QMenu(self)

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

    def list_files_in_folder(self, folder_path):
        try:
            # Ensure the path exists and is a directory
            if not os.path.exists(folder_path):
                raise FileNotFoundError(f"Path '{folder_path}' does not exist.")
            if not os.path.isdir(folder_path):
                raise NotADirectoryError(f"Path '{folder_path}' is not a directory.")

            # List only files (not subdirectories)
            files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]

            return files

        except (FileNotFoundError, NotADirectoryError) as e:
            print(f"Error: {e}")
            return []
        except Exception as e:
            print(f"Unexpected error: {e}")
            return []


    def display_transactions(self, is_open):
        """
        Display all transactions in the table view.

        Parameters
        ----------
        is_open : bool
            Signal indicating if file is loaded
        """
        if self.model.rowCount() == 0:
            self.placeholder.show()
        else:
            self.placeholder.hide()
        if is_open:
            self.transaction_cache = self.data_stream.file_manager.display_transactions
            self.model.rows = self.transaction_cache
            self.model.layoutChanged.emit()







    # (((((((((((((((((((((((((((   FOMRS AND FROM MANAGEMENT   )))))))))))))))))))))))))))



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

        if hasattr(self, 'create_form') and self.create_form:
            self.create_form.deleteLater()

        self.create_form = form_class()
        
        self.form_pocket.addWidget(self.create_form)
        self.request_form.request.connect(self.data_stream.receive)
        self.forms_container.setGeometry(0,0,0,0)

    
    # Wait a moment for it to render, THEN position it
        QTimer.singleShot(10, lambda: self.position_form())

        if not self.forms_open:
            QTimer.singleShot(10, self.fade_in)
        else:
            self.close_form()

    def interpret_request(self, message = None):
        print("You have connected to the message.....")
        if message:
            self.data_stream.process_pattern(message)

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

    def check_scroll_position(self, value):
        sb = self.transaction_view.verticalScrollBar()
        last = self.data_stream.file_manager.get_last_transaction_date() 
        if value == sb.maximum(): 
            if self.data_stream.file_manager.file_cabinet.transactions_folder.get('end_of_data'):
                return
            
            self.data_stream.file_manager.update_display_data()
            self.display_transactions(is_open = True)


    def position_form(self):    
        print("Positinoing form in the layout..........")
        full_width = self.full_page_widget.width()
        full_height = self.full_page_widget.height()
        print(f"full height:{full_height}, full width:{full_width}")
  
        form_x = full_width  -850
        form_y = full_height  -400
        
        print(f" the final positino is x:{form_x} - y:{form_y}")
        self.forms_container.move(form_x, form_y)



    def load_file(self, item):
        filename = item.text()
        print("Loading file:", filename)
        # TODO: integrate with your DataStream/Ledger
        if self.autoload_checkbox.isChecked():
            settings = QSettings("MyCompany", "MyApp")
            settings.setValue("autoload_file", filename)



class TransactionDelegate(QStyledItemDelegate):
    def paint(self, painter, option, index):
        row = index.model().rows[index.row()]
        if row["type"] == "header":
            painter.fillRect(option.rect, QColor("#000000"))
        else:
            painter.fillRect(option.rect, QColor("#0f0f0f"))
        
        super().paint(painter, option, index)



def set_library_entrance(self):
    self.general_ledger_card = QFrame()
    self.subsidary_Ledger_card = QFrame()
    
    self.general_ledger_layout = QVBoxLayout()
    self.subsidary_ledger_layout = QVBoxLayout()

    general_label = QLabel("GENERAL LEDGER")
    subsidary_label = QLabel("SUBSIDARY LEDGER")



class LedgerCard(QFrame):

    card_clicked = Signal(int)

    def __init__(self, location:int, name:str, title:str, details:dict ):
        super().__init__()

        self.location = location
        self.seperator = QFrame()
        self.seperator.setFrameShape(QFrame.VLine)
        self.seperator.setLineWidth(2)
        self.v_layout = QVBoxLayout()
        self.setLayout(self.v_layout)
        self.setObjectName(name)
        self.setMaximumHeight(300)
        self.setMaximumWidth(350)
        self.title = title
        self.details = details
        self.detail_labels = {}
        self.sub_headers = {}
        self.header_label = QLabel()
        # self.setStyleSheet("QFrame#{name} { border: 2px solid steelblue; background-color: transparent;}")
        self.v_layout.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Minimum)

        print(f"Source:  {self}   __init__...")
        print("checking inside the instance card")
        print(f"data:   {self.details}")
        print(self.title)
        self.create_content()
        self.style_content()
        self.fill_card()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.card_clicked.emit(self.location)

    def create_content(self):
        self.header_label.setText(self.title)
        if self.details:
            print("found details......")
            print(self.details)
            for key, text in self.details.items():
                self.detail_labels[key] = QLabel(text)
                print(self.details[key])
                if key not in self.sub_headers:
                    self.sub_headers[key] = QLabel(key)
                print("final sub headers:")
                print(self.sub_headers)
        

    def fill_card(self):
        self.v_layout.addWidget(self.header_label)
        self.v_layout.addWidget(self.seperator)
        if self.details:
            for key, item in self.detail_labels.items():
                self.spacer = QSpacerItem(0, 10, QSizePolicy.Expanding, QSizePolicy.Minimum)
                self.v_layout.addWidget(self.sub_headers[key])
                self.v_layout.addWidget(item)
                self.v_layout.addSpacerItem(self.spacer)

    
    def style_content(self):
       
        self.header_label.setStyleSheet("QLabel {color: #D1D1D1; background-color: transparent;" \
        "                                               border: none; font-family: 'Nexa'; font-size: 32px}")
        if self.detail_labels:
            for detail in self.detail_labels.values():
                detail.setStyleSheet("QLabel {color: #D1D1D1; background-color: transparent;" \
        "                                               border: none; font-family: 'Nexa'; font-size: 22x}")
                
        if self.sub_headers:
            for sub in self.sub_headers.values():
                sub.setStyleSheet("QLabel {color: #D1D1D1; background-color: transparent;" \
        "                            border: none; font-family: 'Nexa'; font-size: 26px}")
                

class LibraryEntrance(QFrame):

    clicked = Signal()

    def __init__(self, name:str, title:str, details:dict):
        super().__init__()

        self.name = name
        self.title = title
        self.details = details
        self.setObjectName(name)
        self.setStyleSheet("QFrame#{name} { border: 2px solid steelblue; background-color: transparent;}")
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Minimum)
        self.setMaximumHeight(300)
        self.v_layout = QVBoxLayout()
        self.setLayout(self.v_layout)
        self.header_label = QLabel()
        self.detail_labels = {} 
        self.create_content()
        self.style_content()    
        self.fill_card()    

# from PySide6.QtCore import QSize
# class LibraryFrame(QFrame):
#     def size_hint(self):
#         return QSize(400, 400)


# from PySide6.QtCore import QSize
# class AccountViewContainer(QFrame):
#     def sizeHint(self):
#         return QSize(600, 400)