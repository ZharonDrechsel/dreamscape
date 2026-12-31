

from email import header
import os
from PySide6.QtGui import (QFont, QColor)
from PySide6.QtWidgets import (QVBoxLayout, QSpacerItem, 
                               QHBoxLayout, QWidget, 
                               QStackedLayout, QPushButton, 
                               QLabel, QStyledItemDelegate,
                               QCheckBox, QFrame,
                               QSizePolicy, QScrollArea, 
                               QTableView, QHeaderView, 
                               QGraphicsOpacityEffect)

from PySide6.QtCore import(QSettings, Qt, QEasingCurve, 
                           QPropertyAnimation, Signal, 
                           QRect, QTimer, QPoint )
from click import option

# ==================================
    # CUSTOM IMPORTS
# ==================================

from ..skyline import SkyLine
from .components.environments import LibraryEnvironment
from .graphs.budget_performance import (FixedCategoryGraph, GoalProgress, Spending )

from ..gui.views.expenseview import ExpenseView
from ..gui.components.activity import ActivityWindow
from ..gui.views.cash_flow_view import CashFlowView 
from ..gui.views.transaction_model import TransactionModel
from ..gui.views.accounts_view import AccountView

from ..gui.account_balance_update_form import AccountBalanceUpdateForm
from ..gui.components.form import (NewTransactionEntryRequest, 
                                   FixedExpenseUpdateRequest, 
                                   IncomeEntryRequest,
                                    GoalUdateRequest,
                                    AllocationCreationForm, Form )



class Library(QWidget):
    """
    Library serves as the central data access, storage, and display page. The full ledger is available,
    to display current account balances, transaction, incomes, and fixed expenses  

    Parameters
    ---------
        QWidget (Qt widget class) :  Page widget.

    Attributes
    ------------
        files_loaded  :  Qt signal used to refreh page data.
        horizon_expanded  : A boolean signal for the notificaation panel.

    Notes
    -----
    - File access can be accessed global, but the full display content is only the ledger.
    - Functonalty and capabilities are in the library evnvironment
    - Do not change or edit views, as they are specificllyl loaded to handle the database
        
    See Also
    ---------
        Office (page widget) : Analytics and reporting page
        LivingRoom (page widget) : Overview and dashboard page:
    """

    files_loaded = Signal(bool)
    horizon_expanded = True # Track the state of the horizon panel for animation
    selections_expanded = False
    card_clicked = Signal()



    def __init__(self, system, data_stream, controller, comm):

        """
        Initialize Library Class notes for page set up

        Parameters
        ----------
        system : SystemRecords
            Central system controller for navigation, preferences, and updates.
        data_stream : Data
            Centralized routing module used by Accounting and Budgeting.
        controller : dict
            Page dictionary containing instantiated page classes for cross-access.
        comm : QWidget
            Communication portal for requests and responses.

        Attributes
        ----------
        system_records : SystemRecords
            Reference to the central system controller.
        data_stream : Data
            Shared data routing and access layer.
        controller : dict
            Page registry for navigation and remote access.
        comm : QWidget
            Communication interface for system messaging.
        skyline : QWidget
            Global header widget containing user input and notifications.
        file_cabinet : Ledger
            Ledger-backed storage and retrieval interface for library data.
        income : float
            Total income queried from the database
        expenses : float
            total fixed expenses queired from the database
        
        """

        super().__init__()


        # =======================   INITIALIZATION AND SYSTEM ACCESS ==============================


        self.system_records = system   
        self.data_stream = data_stream  
        self.communications = comm
        self.file_cabinet = self.data_stream.file_manager.file_cabinet
        
        self.skyline = SkyLine(data_stream)
        self.skyline.set_header_content()

        income = self.data_stream.request_total_incomes()
        expense = self.data_stream.request_total_expenses()
        self.transaction_cache = self.data_stream.file_manager.display_transactions
        


        # =====================   LAYOUT AND WIDGET INTANTIATION  ====================


        # -------------- Stack Layouts --------------
        
        self.library_stack = QStackedLayout() # main section directory stack, holds all ledgers
        self.desktop_layout = QStackedLayout() # general ledger pages


        # -------------- Content Areas -------------
        
        self.page_layout = QVBoxLayout() 
        self.full_horzontal_layout = QHBoxLayout() # full page horizonatl area
        self.file_area_layout = QVBoxLayout() # vertical for the disaply area only
        self.horizontal_dispay_content = QHBoxLayout() # central display horizoonal area
        self.account_options_layout = QHBoxLayout() # layout for the ledger pages
        self.side_panel_layout = QVBoxLayout() # panel selectino vertical display.

        
        # --------- -comopnent layouts ----------
        
        self.form_pocket = QHBoxLayout() # layout for the form
        form_expansion_layout = QVBoxLayout() # layout for expansion
        self.response_layout= QHBoxLayout() # system message disaplay widget layout
        self.entry_layout = QHBoxLayout()  # user entry field
        self.selection_layout = QVBoxLayout()
        self.ledger_area = QVBoxLayout() # layout for the main generall ledger page
        self.align_layout = QVBoxLayout() # layou t for aligning ledger options to the top of the page

        # ------------- Content Containers --------------

        self.full_page_widget = QFrame() # full page excluding left side panel
        self.desktop_widget = QFrame() # container for desktop stack
        self.library_frame = QFrame() # container for library stack
        self.ledger_container = QFrame() # container for ledger and ledger options
        self.panel = QFrame() # left side panel for section selection
        self.main_frame = QFrame()
        
        # -------------- Component Containers -----------

        self.forms_container = QFrame() # frame for animation on forms
        self.page_binder = QFrame()
        self.selection_menu = QFrame()
        

        # ----------------- Custom Widgets ---------------

        self.create_form = None # dynamic form widget
        self.request_form = Form() # Base form class and funcitnoality
             
        self.budget_performance = FixedCategoryGraph(income, expense) # bar graph for income vs expenses 
        self.spending = Spending() # pie chart for spending expenses  
        self.progress_bar = GoalProgress(data = self.data_stream) # progerss bar towards savings goal
        self.activity = ActivityWindow(data = self.data_stream) # updateable scroll area bro general information 

        self.transaction_form = NewTransactionEntryRequest()    
        self.fixed_expense_form = FixedExpenseUpdateRequest()  
        self.account_update_form = AccountBalanceUpdateForm()   
    
        self.accounts_file = AccountView(self.data_stream)
        self.cash_flow = CashFlowView(self.data_stream)
        self.transaction_view = QTableView()
        self.lib_env = LibraryEnvironment()
        self.expnseview = ExpenseView(files = self.data_stream)
        
        
        self.entry = self.lib_env.interaction_window
        self.response = self.lib_env.response_info

        # ======================   WIDGET CONFIGURATION  =========================


        # Comm and response styling and cnfiguraton
        self.response.setObjectName("library_response")
        self.entry.setStyleSheet("QLineEdit {font-size: 20px; background-color: #0f0f0f; border: 3px outset #0d1f3c; border-radius: 3px}")
#         self.response.setStyleSheet("""
#         QTextBrowser#library_response  {
#                                     border-top: 4px solid #1a03b7;
#             background: transparent;
#             color: #b1daff;
#             font-family: 'Cabin';
#             font-size: 24px;
#             border: none;
#             padding: 15px;
#                                     letter-spacing: 1px;
#         }
#     """)
#         self.response.viewport().setStyleSheet("""
#     background: qlineargradient(
#         x1:0, y1:0, x2:0, y2:1,
#         stop:0 #2d2222,
#         stop:1 #0f0f0f
#     );
# """)
        
        
        self.response.setMaximumWidth(250)
        self.entry.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)

        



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
        
        self.placeholder = QLabel("No transactions yet", self.transaction_view)
        self.placeholder.setAlignment(Qt.AlignCenter)
        self.placeholder.hide()
        
        # ----- Preperation  -------

        self.library_frame.setLayout(self.library_stack)
        self.desktop_widget.setLayout(self.desktop_layout)  
        self.main_frame.setLayout(self.file_area_layout)   
        self.panel.setLayout(self.side_panel_layout)
        self.selection_menu.setLayout(self.selection_layout)
        
        self.forms_container.setLayout(form_expansion_layout)
        self.forms_container.setAttribute(Qt.WA_TransparentForMouseEvents, True)
        self.form_pocket.setAlignment(Qt.AlignRight | Qt.AlignBottom)

    
        self.desktop_widget.setObjectName('display')
        self.page_layout.addWidget(self.skyline)


        self.headers = {"files": QLabel("Files"), "settings": QLabel("Settings")}

        self.section_content_buttons = {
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

        self.catelog = {"general_ledger": ["transaction_content", "account_content", "cash_flow_content", "budgeting_content"],
                        "subsidary_ledger": ["trial_balance"],
                            "file_options": ["reports_content", "transactional_history"],
                            "system_settings": [],
                            "user_preferences": []
        }

        self.section_map = {"files": ["general_ledger", "subsidary_ledger", "file_options"],
                        "settings": ["system_settings", "user_preferences"]}
        


        self.test_panel = LibrarySection(headers=self.headers, 
                                         section_content_buttons=self.section_content_buttons, 
                                         sub_sections=self.sub_sections, 
                                         section_map=self.section_map, 
                                         catelog=self.catelog)



        # self.option_styles = self.style_panel_options()
        self.design_layout_blueprint()
        self.build_sturcture()
        self._create_account_view()
        self._create_transaction_view()
        self.desktop_layout.addWidget(self.cash_flow)
        self.add_cash_flow()

        self.menu_point = None # for form placement

        form_expansion_layout.addLayout(self.form_pocket)

        
        
        self.desktop_widget.setObjectName('desktop')
        self.horizontal_dispay_content.setContentsMargins(10, 10, 10, 10)
     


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
        self.transaction_form.request.connect(self.interpret_request)
        # self.library_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
        # self.setMaximumHeight(980)
        section_keys = list(self.section_content_buttons.keys())
        sub_keys = list(self.sub_sections.keys())
        

        from functools import partial

    #
        for i, section in enumerate(section_keys, start=1):
            self.section_content_buttons[section].clicked.connect(
                lambda _, k=section, idx=i: (
                    self.set_selected(k),
                    self.library_stack.setCurrentIndex(idx)
                )
            )
        for i, sub_section in enumerate(sub_keys):
            self.sub_sections[sub_section].clicked.connect(
                lambda _, k=sub_section, idx=i: (
                    self.set_selected(k),
                    self.desktop_layout.setCurrentIndex(idx)
                )
        )

    def set_selected(self, key):
        # clear all
        for btn in self.section_content_buttons.values():
            btn.setProperty("selected", False)
            btn.style().unpolish(btn)
            btn.style().polish(btn)

        for btn in self.sub_sections.values():
            btn.setProperty("selected", False)
            btn.style().unpolish(btn)
            btn.style().polish(btn)

        # set selected
        if key in self.section_content_buttons:
            btn = self.section_content_buttons[key]
        else:
            btn = self.sub_sections[key]

        btn.setProperty("selected", True)
        btn.style().unpolish(btn)
        btn.style().polish(btn)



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

        self.full_horzontal_layout.addWidget(self.test_panel)  ## add the side panel as a doorway first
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
                                            QTableView::item {border: none;}
           
        """)
        # self.transaction_view.viewport().setStyleSheet("background-color: transparent;")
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
       

        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)  # type
        # header.setSectionResizeMode(1, QHeaderView.Fixed)              # amount
        header.setDefaultSectionSize(200)                              # pin amount width
        header.setSectionResizeMode(1, QHeaderView.Stretch)            # description takes rest
    
    
    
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
        
        self.accounts_file.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)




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
            QTimer.singleShot(10, self.crossfade(self.forms_container, self.forms_container))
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
            end_of_data=self.data_stream.get_last_transaction() 
            if end_of_data:
                  return
            self.data_stream.refresh_UI()
            self.display_transactions(is_open = True)


    def position_form(self):    
        print("Positinoing form in the layout..........")
        full_width = self.full_page_widget.width()
        full_height = self.full_page_widget.height()
        print(f"full height:{full_height}, full width:{full_width}")
  
        form_x = full_width  -950
        form_y = full_height  -400
        
        print(f" the final positino is x:{form_x} - y:{form_y}")
        self.forms_container.move(form_x, form_y)



    def load_file(self, item):
        filename = item.text()
        # TODO: integrate with your DataStream/Ledger
        if self.autoload_checkbox.isChecked():
            settings = QSettings("MyCompany", "MyApp")
            settings.setValue("autoload_file", filename)


    def crossfade(self, outgoing, incoming, duration=100):
        from PySide6.QtCore import QParallelAnimationGroup, QTimer
        
        # outgoing fade out

        out_effect = QGraphicsOpacityEffect(outgoing)
        outgoing.setGraphicsEffect(out_effect)
        out_anim = QPropertyAnimation(out_effect, b"opacity")
        out_anim.setDuration(duration)
        out_anim.setStartValue(1.0)
        out_anim.setEndValue(0.0)
        
        # incoming fade in
        in_effect = QGraphicsOpacityEffect(incoming)
        incoming.setGraphicsEffect(in_effect)
        in_effect.setOpacity(0)
        in_anim = QPropertyAnimation(in_effect, b"opacity")
        in_anim.setDuration(duration)   
        in_anim.setStartValue(0.0)
        in_anim.setEndValue(1.0)
        
        group = QParallelAnimationGroup()
        group.addAnimation(out_anim)
        group.addAnimation(in_anim)        
        self._crossfade = group  # keep reference
        group.start()


class TransactionDelegate(QStyledItemDelegate):
    def paint(self, painter, option, index):
        from PySide6.QtGui import QLinearGradient, QColor, QBrush
        row = index.model().rows[index.row()]
        rect = option.rect
        gradient = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        gradient.setColorAt(0.0, QColor("#4e5481"))
        gradient.setColorAt(1.0, QColor("#0f0f0f"))
        if row["type"] == "header":
            # painter.fillRect(option.rect, QColor("#1a1a1a"))
            painter.fillRect(rect, QBrush(gradient))
        else:
            painter.fillRect(option.rect, QColor("#0f0f0f"))
        option.displayAlignment = Qt.AlignVCenter | Qt.AlignLeft
        super().paint(painter, option, index)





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

        self.create_content()
        self.style_content()
        self.fill_card()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.card_clicked.emit(self.location)

    def create_content(self):
        self.header_label.setText(self.title)
        if self.details:
            for key, text in self.details.items():
                self.detail_labels[key] = QLabel(text)
                if key not in self.sub_headers:
                    self.sub_headers[key] = QLabel(key)
        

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


class LibrarySection(QFrame):

    section_clicked = Signal(int)

    def __init__(self, headers:dict, section_content_buttons:dict, sub_sections:dict, catelog:dict, section_map:dict):
        super().__init__()
        # self.setObjectName("library_section")
        self.blanket = QVBoxLayout()
        self.setLayout(self.blanket)
        # self.setStyleSheet("QFrame#library_section { border: 2px solid steelblue; background-color: transparent;}")
        self.headers = headers
        self.section_content_buttons = section_content_buttons
        self.sub_sections = sub_sections
        self.catelog = catelog
        self.section_map = section_map

        self.fill_section()
        self.style_content()
        self._set_font()



    def fill_section(self):

        for key, header in self.headers.items():
            self.blanket.addWidget(header)
            self.blanket.setAlignment(header, Qt.AlignLeft)
            for sub in self.section_map[key]:
                self.blanket.addWidget(self.section_content_buttons[sub])
                self.blanket.setAlignment(self.section_content_buttons[sub], Qt.AlignLeft)
                for sub_sec in self.catelog[sub]:
                     if sub_sec in self.catelog[sub]:
                        self.blanket.addWidget(self.sub_sections[sub_sec])
                        self.blanket.setAlignment(self.sub_sections[sub_sec], Qt.AlignLeft)
                 

    def style_content(self):
        button_style = """
        QPushButton {
            border-left: 2px ridge white;
            border-right: 0px;
            border-bottom: 0px;
            border-top: 0px;
            background-color: transparent;
            color: #bababa;
            padding-left: 10px;
        }

        QPushButton[selected="true"] {
            border-left: 4px solid steelblue;
        }

        QPushButton[selected="false"] {
            border-left: none;
        }
        """

        for button in self.section_content_buttons.values():
            button.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
            button.setStyleSheet(button_style)


        sub_button_style = """
            QPushButton {
                border: 10px;
                background-color:transparent;
                color: #3f3f3b;
                padding-left: 15px;
        }

        QPushButton[selected="true"] {
            border-left: 4px solid steelblue;
        }

        QPushButton[selected="false"] {
            border-left: none;
            }
        """

        for button in self.sub_sections.values():
            button.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)
            button.setStyleSheet(sub_button_style)

        label_style= """
            QLabel { 
            border: 0px;
            background-color: transparent;
            color: "steelblue";
            }"""
        

        for label in self.headers.values():
            label.setStyleSheet(label_style)
            label.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)


        
    def _set_font(self):
        """Create table of contents buttons for account categories."""
        # Create font

        section_font = QFont()
        section_font.setFamily("Nexa")
        section_font.setPointSize(16)
        section_font.setBold(True)
        section_font.setItalic(False)

        sub_section_font = QFont()
        sub_section_font.setFamily("Nexa")
        sub_section_font.setPointSize(14)
        sub_section_font.setBold(False)
        sub_section_font.setItalic(False)

        header_font = QFont()
        header_font.setFamily("Nexa")
        header_font.setPointSize(18)
        header_font.setBold(True)
        header_font.setItalic(False)

        for header in self.headers.values():
            header.setFont(header_font)
        for button in self.section_content_buttons.values():
            button.setFont(section_font)
        for button in self.sub_sections.values():
            button.setFont(sub_section_font)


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



