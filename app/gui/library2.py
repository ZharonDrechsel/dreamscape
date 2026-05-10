from PySide6.QtWidgets import  QVBoxLayout, QHBoxLayout, QWidget, QStackedLayout, QPushButton, QLabel
from PySide6.QtWidgets import QListWidget, QCheckBox, QFrame, QSizePolicy, QFormLayout
from PySide6.QtCore import QSettings, Qt
from PySide6.QtCore import QEasingCurve
from PySide6.QtCore import QPropertyAnimation
from PySide6.QtCore import Signal
from PySide6.QtCore import QRect
import os

from ..skyline import SkyLine
from ..gui.account_balance_update_form import AccountBalanceUpdateForm # type: ignore
from ..ritualUI import RitualUI 

# from ..gui.transaction_form import TransactionForm # type: ignore
from ..gui.views.expenseview import ExpenseView
from ..accounting import queries as query
from ..accounting import computations as comp
from .components.communications import Communications 
from ..gui import messages as message
from .graphs.budget_performance import FixedCategoryGraph
from .graphs.budget_performance import Spending
from .graphs.budget_performance import GoalProgress
from ..gui.components.communications import Communications
from ..gui.components.activity import ActivityWindow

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
    
    def __init__(self, system_records, data_stream, controller, comm):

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



        self.system_records = system_records   # system module for gui updates and global functions 
        self.data_stream = data_stream   # data manager for all data access and management across the application
        self.file_cabinet = self.data_stream.file_manager.file_cabinet

        self.skyline = SkyLine(data_stream)
        self.comm = Communications(data_stream=self.data_stream)   # communications component for handling interactions and messages across the application          
        self.analyst_panel = RitualUI()  # layout for the interactvive text editor panel

        self.skyline.set_header_content()

        income = self.data_stream.request_total_incomes()
        expense = self.data_stream.request_total_expenses()
        


        # (((((((((((((((((((((     LAYOUT CREATION     )))))))))))))))))))))
        


        self.page_layout = QVBoxLayout() # layout for the entire page
        self.layout_area = QHBoxLayout() # top section layout for the financial overview and other top page widgets
        self.overview_layout = QVBoxLayout()  # layout for overview alignment
        self.reminders_layout = QVBoxLayout() # for vertical placement of reminders
        self.comm_layout = QVBoxLayout() # layout for the communications panel on the right
        self.graph_layout = QVBoxLayout() 
        self.tester = QVBoxLayout()
        self.v_layout = QVBoxLayout() # uncertain
        self.side_panel_layout = QVBoxLayout()
        self.forecast_button_layout = QHBoxLayout() # layout for the forecast button
        self.file_options_layout = QFormLayout()
        self.books = QStackedLayout()
        
        self.obligation_frame = QFrame()
        self.obligation_layout = QVBoxLayout()
        self.obligation_signal = QFrame()
        
        # Widgets and components
        self.reminder_widget = QWidget()
        self.goal_update_card = QFrame()
        self.overview_widget = QFrame()


        self.budget_performance = FixedCategoryGraph(income, expense)
        self.spending = Spending()
        self.progress_bar = GoalProgress(data = self.data_stream)
        self.activity = ActivityWindow(data = self.data_stream)



        self.file_bookshelf = QListWidget()
        self.file_options_frame = QFrame()
        self.file_options_frame.setObjectName('options_frame')
        
        self.panel_buttons = [QPushButton("\u27A4"), QPushButton("\u27A4"), QPushButton("\u27A4"),QPushButton("\u27A4"), QPushButton("\u27A4"), QPushButton("\u27A4")]# ➤
        self.options = ['Ledger', 'Reports', 'User Files', 'Preferences', 'App Settings', 'Help']
        
        folder = r"C:\Users\zdrec\projects\fin_app"
        
        self.files = self.list_files_in_folder(folder)

        

        layout = QVBoxLayout()
        
        # self.horizon_frame = self.skyline.horizon_frame
        # self.header_layout = self.skyline.header_layout
        # self.header_frame = self.skyline.header_frame
        # self.sky_layout= self.skyline.balance_layout
        # self.balance_layout = self.skyline.balance_card_layout

        # self.header_layout.addStretch()
        # self.header_frame.setMinimumHeight(100)
        # self.header_frame.setFixedHeight(100)      
        # self.sky_layout.addLayout(self.balance_layout)
        # self.sky_layout.addStretch()
        

        label = QLabel("Welcome to the Files page!")
       
        layout.addWidget(self.skyline)
       
        # self.setLayout(layout)
        self.option_styles = self.style_panel_options()
        self.set_panel_options()
        self.set_panel_button_style()

        self.file_options_frame.setStyleSheet(""" QFrame#options_frame {    background-color: #0f0f0f;
        border-radius: 25px;
        border-left: 8px solid #f1cf8a;
                                              border-right: 2px solid #f1cf8a;
                                              border-top: 2px solid #f1cf8a;
                                              border-bottom: 1px solid #f1cf8a;
        padding: 10px;
        margin-left: 8px;
                                              margin-right: 2px;

                                              }""")  
        self.file_options_frame.setLayout(self.file_options_layout)
        self.side_panel_layout.addWidget(self.file_options_frame, stretch=1)
        
        layout.addStretch()
        self.library_layout = QHBoxLayout()
        self.reports_bookshelf = QVBoxLayout()
        self.test_layout = QVBoxLayout()
        self.file_bookshelf.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Expanding)

        self.library_layout.addLayout(self.side_panel_layout)
        self.library_layout.addWidget(self.file_bookshelf)
        
        # self.library_layout.addStretch(2)
        # self.library_layout.addLayout(self.reports_bookshelf)
        # self.library_layout.addStretch(1)
        # self.library_layout.addLayout(self.test_layout)
        # self.library_layout.addStretch(1)

        report_place_hoder = QLabel("Reports are listed here.")
        report_place_hoder.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
        test_placeholder = QLabel("A bookshelf for acounts and balances")
        test_placeholder.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
        self.library_layout.addWidget(report_place_hoder)
        self.library_layout.addWidget(test_placeholder)
      
        
   
        layout.addLayout(self.library_layout, stretch=1)
  
        # self.ledger = self.system_records.ledger
        forecast_button_layout = QHBoxLayout() # layout for the forecast buttons in panel
        forecast_button = QPushButton("forecast")
        forecast_button_layout.addWidget(forecast_button)
        
        layout.addLayout(forecast_button_layout)
        button_layout = QHBoxLayout()
        load_button = QPushButton("Load Files")
        
        button_layout.addWidget(load_button)
        layout.addLayout(button_layout)


        self.file_bookshelf.addItems(self.files)
        self.file_bookshelf.itemDoubleClicked.connect( self.load_file)
        load_button.clicked.connect(self.load_file)

        # Autoload checkbox
        self.autoload_checkbox = QCheckBox("Autoload selected file on startup")

        layout.addWidget(QLabel("Available Files"))
        # layout.addWidget(self.file_bookshelf)
        layout.addWidget(self.autoload_checkbox)
        
        self.setLayout(layout)


        self.horizon_frame = self.skyline.horizon_frame # hidale notificaion panel in skyline
        self.animation = QPropertyAnimation(self.horizon_frame, b"geometry")
        self.animation.setDuration(400)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        forecast_button.clicked.connect(self.toggle_header)

        # self.system_records.archive_opened.connect(self.display_transactions) ## connect file opened signal to display transactions method
        self.full_horizon_height = self.horizon_frame.sizeHint().height() ## full height of the horizon frame for animation
    
    def set_panel_options(self):
        for i, option in enumerate(self.option_styles, start = 0):
            option = option
            index = i
            match = self.panel_buttons[index]
            match.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)

            self.file_options_layout.addRow(option, match )
      
    def style_panel_options(self):
        styled_options = []
        for option in self.options:
            label = QLabel(option)
            label.setStyleSheet("""
        QLabel { color: white;
                                font-size: 22px;
                                font-weight: bold;
                                font-family: Arial;}""")
            styled_options.append(label)
        return styled_options
    


    def set_panel_button_style(self):
        for button in self.panel_buttons:
            button.setStyleSheet("""
QPushButton { background-color: #0f0f0f;
                                 border: 0px;
                                 font-size: 22px;
                                 font-weight: bold;
                                 padding-left: 10px;}""")
    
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

    # Example usage

    
  



    # def list_files_in_folder(folder_path):
    #     from pathlib import Path
    #     try:
    #         p = Path(folder_path)
    #         if not p.exists():
    #             raise FileNotFoundError(f"Path '{folder_path}' does not exist.")
    #         if not p.is_dir():
    #             raise NotADirectoryError(f"Path '{folder_path}' is not a directory.")

    #         # List only files
    #         return [f.name for f in p.iterdir() if f.is_file()]

    #     except (FileNotFoundError, NotADirectoryError) as e:
    #         print(f"Error: {e}")
    #         return []
    #     except Exception as e:
    #         print(f"Unexpected error: {e}")
    #         return []

    # Example usage




    def load_file(self, item):
        filename = item.text()
        print("Loading file:", filename)
        # TODO: integrate with your DataStream/Ledger
        if self.autoload_checkbox.isChecked():
            settings = QSettings("MyCompany", "MyApp")
            settings.setValue("autoload_file", filename)
        # self.load_files()
        # forecast_button.clicked.connect(self.load_files)
        # self.load_files()
        
    # def add_transaction(self, transaction):
    #     self.records.append(transaction)

    # def add_account(self, account):
    #     self.records.append(account)
  
    # def load_files(self):
    #     # self.file_manager.load_records()
    #     data_manager= Data(self.file_manager)
    #     self.file_manager.open_file_cabinet()
    #     print(type(self.file_manager))

        


