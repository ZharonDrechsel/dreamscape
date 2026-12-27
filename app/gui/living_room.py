#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0

import locale
from datetime import datetime
from PySide6.QtGui import QFont
locale.setlocale(locale.LC_ALL, '')

from PySide6.QtWidgets import (QVBoxLayout, QHBoxLayout, QWidget, QPushButton,QFrame, QGridLayout, 
                               QLineEdit, QLabel, QSpacerItem, QSizePolicy, QGraphicsOpacityEffect,
                               QTextEdit, QSplitter)


from PySide6.QtMultimedia import QSoundEffect

from PySide6.QtCore import  (QRect, QEasingCurve, QUrl, QParallelAnimationGroup, QTimer, QPropertyAnimation, Qt, QPoint)
from PySide6.QtGui import QRegion

# ------------------------------ Local Imports ------------------ --------------

from ..ritualUI import RitualUI 
from ..skyline import SkyLine # type: ignore
from ..gestures import PulsingBeacon
from .graphs.budget_performance import (FixedCategoryGraph, Spending, GoalProgress)

from ..gui import display_library as dl
from ..gui.components.environments import LivingRoomEnvironment 
from ..gui.components.activity import ActivityWindow
from ..gui import messages as message
# from ..gui.account_balance_update_form import AccountBalanceUpdateForm
from ..gui.components.form import (NewTransactionEntryRequest, GoalUdateRequest, AllocationCreationForm,
                                   IncomeEntryRequest, FixedExpenseUpdateRequest)


from ..accounting import computations as comp







class LivingRoom(QWidget):
    """
    LivingRoom is the main dashboard page of the application, providing an overview 
    of the user's financial status, upcoming obligations, and interactive tools 
    for financial management. It serves as the central hub for accessing various 
    features and insights related to the user's finances.
    
    Key Features:
    - Financial Overview: Displays key financial metrics such as total income, 
      expenses, and available funds.
    - Bill Reminders: Shows upcoming bills and their due dates, helping users
        stay on top of their financial obligations.
    - Interactive Panels: Provides access to interactive tools like the analyst
        panel for financial analysis and the communications panel for managing 
        interactions and messages.
    - Graphical Insights: Includes visual representations of financial data, such
        as budget performance graphs and goal progress indicators, to help users
        understand their financial health at a glance.
    """
    
    horizon_expanded = False # Track the state of the horizon panel for animation
    forms_open = False
    
    def __init__(self, system, data_stream, controller, comm):
        super().__init__()


        ## _____________________ Initialization and System Access _____________________


        self.system_records = system   # system module for gui updates and global functions 
        self.data_stream = data_stream  
        self.file_cabinet = self.data_stream.file_manager.file_cabinet
        self.comm = system.communications
        self.controller = controller

        self.skyline = SkyLine(data_stream)
        self.analyst_panel = RitualUI() 

        self.skyline.set_header_content()

        income = self.data_stream.request_total_incomes()
        expense = self.data_stream.request_total_expenses()

        self.current_index = 0 # for typewriter effect in system messages

        # self.success_sound = QSoundEffect()
        # self.success_sound.setSource(QUrl.fromLocalFile("success_chime.wav"))
        # self.success_sound.setVolume(0.5)
        self.beacon = None



        ## _____________________ Layouts and Widget Set-Up _____________________


        # ---- Page and sectiont layouts ---------

        self.page_layout = QVBoxLayout()        # Full vertical page layout
        self.layout_area = QHBoxLayout()        # Top section
        self.overview_layout = QVBoxLayout()    # Left Vertical for overview
        self.reminders_layout = QVBoxLayout()   # Right side vertical  - reminders and activity
        self.v_layout = QVBoxLayout()           # inner layout for hover labels on pie
        self.obligation_layout = QVBoxLayout()  # why do I have so many 
        self.utility_layout = QHBoxLayout()     # bottom layout horizontal 
        self.gesture_signal = QWidget()         # for th egesture animation
        

        # --------- Utility Layouts ----------
        
        self.tester = QVBoxLayout()             # Container for the form widgets
        self.graph_layout = QVBoxLayout()       # vertical layout for pie chart canvasss
        self.graph_shelf = QHBoxLayout()        # layout for pie chart canvass
        self.response_layout = QHBoxLayout()    # layout for text query
        self.t_form_layout = QHBoxLayout()      # layout for the form
        self.v_form_layout = QVBoxLayout()      # layout for expansion


        # ------ Widgets and Componenets --------

        self.hover_label = QLabel("")
        self.form = None    # placeholder for dynamic form display
        

        self.obligation_frame = QFrame()
  
        
        self.graph_widget = QFrame()        # widget for hover labels
        self.reminder_widget = QWidget()
        self.goal_update_card = QFrame()
        self.overview_widget = QFrame()
        self.period_frame = QFrame()
        self.period_grid = QGridLayout()
        self.monthly_grid = QGridLayout()
        self.monthly_frame = QFrame()    
        self.portal = QFrame() # for the forms button
        self.portal_button_layout = QHBoxLayout()
        
        self.overview_widget.setLayout(self.overview_layout)
        self.reminder_widget.setLayout(self.reminders_layout)
        self.monthly_frame.setLayout(self.monthly_grid)
        self.period_frame.setLayout(self.period_grid)
        self.portal.setLayout(self.portal_button_layout)

        # -------- Custom Widgets -----------

        self.spending = Spending()
        self.progress_bar = GoalProgress(data = self.data_stream)
        self.budget_performance = FixedCategoryGraph(income, expense)

        self.goal_form = GoalUdateRequest()
        allocation_form = AllocationCreationForm()
        self.transaction_form = NewTransactionEntryRequest()

        self.home_env = LivingRoomEnvironment()
        self.activity = ActivityWindow(data = self.data_stream)
        self.forms_container = ResizableFrame()


        self.entry = self.home_env.interaction_window
        self.response = self.home_env.response_info
        self.activity.setMaximumHeight(self.reminder_widget.height() / 2)
        # ----------- Prepare Layouts and Data Structures --------



        self.overview_values = {
            'total_obligations': QLabel("$0.00"),
            'total_fixed_expenses': QLabel("$0.00"),
            'monthly_allocations': QLabel("$0.00"),
            'monthly_available_funds': QLabel("$0.00"),
            'period_allocations': QLabel("$0.00"),
            'total_projected_income': QLabel("$0.00"),
            'period_income': QLabel("$0.00"), 
            'spending_money': QLabel("$0.00"),
            'period_obligations': QLabel("$0.00"),
            'available_funds': QLabel("0.00")
        }

        self.overview_labels = {
            'total_obligations': QLabel('Total Obligations'),
            'total_fixed_expenses': QLabel('Fixed Expenses'),
            'monthly_allocations': QLabel('Monthly Spending'),
            'monthly_available_funds': QLabel('Availble Funds'),
            'period_allocations': QLabel('Period Allocations'),
            'total_projected_income': QLabel('Projected Income'),
            'period_income': QLabel('Pay Period'),
            'spending_money': QLabel('Availible Spending'),
            'period_obligations': QLabel('Period Expenses'),
            'available_funds': QLabel('Availible Funds')
        }
    

        self.portal_button = QPushButton("Request Forms")
        

        self.setLayout(self.page_layout)

        #   --------------------------------------------------


        self._structure_page()
        self._shape_environment()
        self.set_bill_reminders()
        self.build_framework()
        self._fill_environment()
        self.open_overview()
        self.assemble_form_comoponent()
        self.set_request_form_button()

        
        
        

        #  --------------------- Interactive Forms and Panels -------------------

        


        self.response.setObjectName('living_room')
        self.response.setMaximumHeight(350)
        self.reminder_widget.setObjectName("reminders")
        self.reminder_widget.setStyleSheet(
            """QWidget#reminders {
            background: #0f0f0f; 
            border-top: 6px outset #d3a1c0; 
            border-bottom: 2px outset #d3a1c0; 
            border-radius: 6px; 
            padding: 2px;}""")



        self.entry.setStyleSheet("QLineEdit {font-size: 20px; background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,stop:0 #2d2222,stop:1 transparent); border: 3px outset #0d0012; border-radius: 20px}")
        self.response.setStyleSheet("""
        QTextBrowser#living_room {

            background: transparent;
            color: #b1daff;
            font-family: 'Cabin', sans-serif;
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
        stop:1 transparent
    );
""")
    

        # ---------------- Connectons -------------------


        self.skyline.goal_request.connect(self.slide_out_goal_entry)
        self.portal_button.clicked.connect(self.set_request_form_options)
        self.home_env.send.connect(self.data_stream.send_message)
        self.system_records.gesture.connect(self.send_gesture)
        self.data_stream.update_activity.connect(self.fill_channel)
        self.data_stream.page_display.connect(self.display_system_message)      
        self.data_stream.formatted.connect(self.set_formatted_text)



    def assemble_form_comoponent(self):
        self.v_form_layout.addLayout(self.t_form_layout)
        self.forms_container.setLayout(self.v_form_layout)
        self.forms_container.setParent(self)
        self.forms_container.setMaximumHeight(350)
        self.forms_container.setAttribute(Qt.WA_TransparentForMouseEvents, True)



    def set_request_form_button(self):
        self.portal.setStyleSheet("""QFrame { border-left:2px inset #120d1a; border-right: 3px outset #120d1a; border-top: 3px outset #120d1a; border-bottom: 3px outset #120d1a; border-radius: 5px;}""")
        self.portal_button.setStyleSheet("""QPushButton {font-size: 16px; border: none; color: "#a1a1a1";}""")
        
        self.portal_button_layout.setAlignment(Qt.AlignCenter)
        self.portal_button_layout.setContentsMargins(10, 0, 0, 0)
        self.portal_button_layout.setSpacing(10)

    
    
    def fill_channel(self, structure, data_structure):
        print(f"received content in livingroom for activity:\norder -- {structure}\ndata -- {str(data_structure)}")
        self.activity.set_activity(structure, data_structure)

    
    
    def update_hover_display(self, account):
        self.hover_label.setStyleSheet("font-family: Inter; font-size: 12px; color: 0ffffff;")
        if self.data_stream.file_manager.file_cabinet.accounts_folder['accounts']:
            for item in self.data_stream.file_manager.file_cabinet.accounts_folder['accounts']:
                if account and account == item.account_code:
                    print(f" found accout for hover:")
                    print(f"{account.account_name}\n{account.account_type}\n${account.account_balance:.2f}")
                    self.hover_label.setText(f"{account['name']}\n{account['type']}\n${account['balance']:.2f}")
                    self.graph_layout.addWidget(self.hover_label)
        else:
            self.hover_label.clear()
     

    def display_system_message(self, content):

        """ Display system messages with a typewriter effect in the response text browser."""
        self.response.clear()
        self.current_index = 0
        self.timer = QTimer()
        self.timer.timeout.connect(lambda: self.update_text(content))

        QTimer.singleShot(2000, lambda: self.start_typing())

    
    def start_typing(self):

        """Start the typewriter effect."""
        self.timer.start(35)  # Set the interval (50ms per character)


    def update_text(self, text):
        """Update the label with the next character."""
        if self.current_index < len(text):
            self.response.setText(text[:self.current_index + 1])
            self.current_index += 1
            self.response.verticalScrollBar().setValue(
                self.response.verticalScrollBar().maximum()
            )
        else:
            self.timer.stop()  # Stop the timer when the text is fully displayed




    def set_formatted_text(self, message:str):
        self.response.clear()
        self.response.setHtml(message)
        # self.directional_reveal()

    def directional_reveal(self, duration=300):
        effect = QGraphicsOpacityEffect(self.response)
        self.response.setGraphicsEffect(effect)

        anim = QPropertyAnimation(effect, b"opacity")
        anim.setDuration(duration)
        anim.setStartValue(0.0)
        anim.setEndValue(1.0)
        anim.start()


    def _structure_page(self):
        """Fill the external layout structure, the main frame"""
        self.page_layout.addWidget(self.skyline)
        # self.page_layout.addItem(self.top_spacer)
        self.page_layout.addLayout(self.layout_area, 2) 
        
        self.page_layout.addLayout(self.utility_layout)
        self.page_layout.addStretch()
        
        self.page_layout.addStretch()
        self.page_layout.addStretch()
        

    def _shape_environment(self):
        """ Fill internal layouts with widgets and displays"""
        
        
        self.utility_layout.addStretch()
        self.utility_layout.addWidget(self.entry)
        self.utility_layout.addStretch()
        
        self.tester.addStretch()

        self.layout_area.addLayout(self.obligation_layout, 1)
        
        if self.spending.canvass:
            self.graph_shelf.addWidget(self.spending.canvass)    
        self.response_layout.addWidget(self.response)
        self.v_layout.addWidget(self.portal,  0)
        self.v_layout.addWidget(self.graph_widget, 1)
        self.v_layout.addLayout(self.response_layout)
        self.layout_area.addLayout(self.v_layout, 2)


        self.layout_area.addWidget(self.reminder_widget, 1)
        self.layout_area.addStretch()
        
    def _fill_environment(self):
        self.obligation_layout.addWidget(self.monthly_frame)
        self.obligation_layout.addWidget(self.period_frame)
        self.portal_button_layout.addWidget(self.portal_button)
        self.reminders_layout.addWidget(self.activity)
        



    def build_framework(self):
        # self.overview_layout.setContentsMargins(10, 5, 10, 5)
        # self.overview_layout.setSpacing(3)

        self.entry.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        self.utility_layout.setAlignment(Qt.AlignCenter)

        self.response_layout.setAlignment(Qt.AlignCenter)
        self.v_layout.setAlignment(Qt.AlignTop)

        self.overview_layout.setAlignment(Qt.AlignTop)
        self.overview_layout.setAlignment(Qt.AlignLeft)

        self.monthly_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)#2px ridge #0d1f3c  #0d1f3c
        self.period_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)

        self.layout_area.setContentsMargins(20, 20, 20, 20)
        # self.layout_area.setSpacing(15)
        # self.page_layout.setContentsMargins(20, 20, 20, 20)
        
        self.portal.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Minimum)
        


        self.utility_layout.setAlignment(Qt.AlignCenter | Qt.AlignCenter)

        # self.v_layout.setContentsMargins(20, 20, 20, 20)

        # self.utility_layout.setContentsMargins(5, 5, 5, 5)
        # self.utility_layout.setSpacing(3)

        # self.reminders_layout.setContentsMargins(20, 3, 20, 3)
        # self.reminders_layout.setSpacing(2)  
        
        # self.activity.setMaximumHeight(300)
        self.graph_layout.setAlignment(Qt.AlignTop)
        self.layout_area.setAlignment(Qt.AlignTop)
        

        self.request_form_button = QPushButton("Requests")
        self.request_form_button.setStyleSheet(""" QPushButton {color: steelblue; background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #2d2222, stop:1 transparent) font-size: 20px;}""")
        self.overview_widget.setObjectName('overview')
        self.overview_widget.setStyleSheet(""" QFrame#overview {padding: 15px; border-left: 2px ridge #0d1f3c;border-right: 2px ridge #0d1f3c;border-top: 6px ridge #0d1f3c; border-radius: 6px;} """)

        self.tester.setAlignment(Qt.AlignTop)
        self.t_form_layout.setAlignment(Qt.AlignRight | Qt.AlignBottom)

        # self.activity.setFrameShape(QFrame.Panel)


    def show_progress(self):
        if self.progress_bar.canvass:
            self.layout_area.addWidget(self.progress_bar.canvass)


    def slide_out_goal_entry(self, request: bool, duration=200):
        from PySide6.QtCore import QPropertyAnimation, QSize
        if request:
        # Start with height 0 or minimal
            effect = QGraphicsOpacityEffect(self.goal_update_card)
            self.goal_update_card.setGraphicsEffect(effect)
            
            opacity_anim = QPropertyAnimation(effect, b"opacity")
            opacity_anim.setDuration(duration)
            opacity_anim.setStartValue(0)
            opacity_anim.setEndValue(1)
            
            # Animate height to slide down
            height_anim = QPropertyAnimation(self.goal_update_card, b"maximumHeight")
            height_anim.setDuration(duration)
            height_anim.setStartValue(0)
            height_anim.setEndValue(100)  # whatever height you need
            
            anim_group = QParallelAnimationGroup()  # parallel instead of sequential
            anim_group.addAnimation(opacity_anim)
            anim_group.addAnimation(height_anim)
            anim_group.start()
            
            self.goal_update_card._anim = anim_group  # keep reference

        
    def spending_entry_form(self):
        self.goal_update_card.setObjectName("spendingUpdate")
        self.goal_update_card.setStyleSheet("""
#spendingUpdate {
    background-color: transparent;
    border-radius: 6px;
    border: 5px groove;
                        border-color: #444c57; /* golden shimmer */
    padding: 12px;
    margin: 6px;
}
""")
        
        card_layout= QHBoxLayout()

        container_label = QLabel("Baseline Setup")
        container_label.setStyleSheet(""" QLabel {color: #dddddd; background-color: transparent; font-size: 18px; font-family: 'Inter'; letter-spacing:2px;}""")

        container = QVBoxLayout()
        self.goal_update_card.setLayout(container) ## card to hold label and amount
        self.goal_update_card.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        # container.setAlignment(Qt.Align)
        
        label = QLabel('Spending Cash')
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet(""" QLabel {color: #dddddd; background-color: transparent; font-size: 18px; font-family: 'Inter'; letter-spacing:2px;}""")

        goal_entry = QLineEdit()
        goal_entry.setText('0.00')
        goal_entry.setAlignment(Qt.AlignCenter)

        entry_blanket = QVBoxLayout()
        entry_container = QFrame()
        entry_container.setObjectName("spendingEntry")
        entry_container.setLayout(entry_blanket)
        entry_blanket.addWidget(goal_entry)

        container.addWidget(label, Qt.AlignLeft)
        container.addLayout(card_layout)
        card_layout.addWidget(label)
        card_layout.addWidget(entry_container)
        entry_container.setStyleSheet("""QFrame#spendingEntry {border-right: 2px ridge #ofofof;}""")
        meta_label = QLabel("pertinent baseleine info is displayed here")
        meta_label.setStyleSheet(""" QLabel {color: #dddddd; background-color: transparent; font-size: 18px; font-family: 'Inter'; letter-spacing:2px;}""")
        card_layout.addWidget(meta_label)



    def create_revenue_graph(self):
        self.graph_widget.setLayout(self.graph_shelf)
        self.graph = self.budget_performance.canvass
        self.graph_layout.addWidget(self.graph)
        self.graph.setAutoFillBackground(False)
        self.graph.setAttribute(Qt.WA_TranslucentBackground, True)

        self.graph.setMaximumHeight(100)
        self.graph.setMaximumWidth(900)
        self.graph.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        self.graph_widget.setObjectName("graphs")
        self.graph_widget.setStyleSheet(
            """QFrame#graphs {border-left: 1px ridge #0d1f3c;
              border-right: 1px ridge #0d1f3c;
              border-top: 1px ridge #0d1f3c;
              border-bottom: 6px ridge #0d1f3c;
              border-radius: 6px; 
              padding: 2px;
              background: #0f0f0f}"""
              )



    def set_bill_reminders(self):
        today = datetime.now()
        now = today.date()
        upcoming = None
        expenses = None
        if not self.data_stream.file_manager.file_cabinet.expenses_folder['monthly_bills']:
            upcoming = []
            expenses = []
        else:
            expenses = self.data_stream.file_manager.file_cabinet.expenses_folder['monthly_bills']
            upcoming = [item for item in expenses if item.due_date > now] 

        if not upcoming:
            no_expense_label = QLabel("There are no reminders to display.")
            no_expense_label.setStyleSheet("font-family: 'Inters'; font-size: 22px; font-weight: bold; color: #4682b4")
            self.reminders_layout.addWidget(no_expense_label)
            no_expense_label.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
            return
        print(f"upcoming:  {upcoming}")
        if upcoming: 
            next_item = min(upcoming, key=lambda x: x.due_date) 
            self.load_bill_reminder(next_item)

        else: next_item = None
        


        
    
    def load_bill_reminder(self, item):
        print('Attempting to load the bills reminder......')
        row_frame = QFrame()
        row_blanket = QHBoxLayout()
        status_layout = QHBoxLayout()
        status_frame = QFrame()
        a_seperator = QFrame()
        b_seperator = QFrame()
        c_seperator = QFrame()
        
        row_frame.setLayout(row_blanket)
        status_frame.setLayout(status_layout)


        a_seperator.setFrameShape(QFrame.VLine)
        a_seperator.setLineWidth(2)
        b_seperator.setFrameShape(QFrame.VLine)
        b_seperator.setLineWidth(2)
        c_seperator.setFrameShape(QFrame.VLine)
        c_seperator.setLineWidth(2)

        status = QLabel(f"{item.status.capitalize()}")
        status.setStyleSheet("font-size: 26px; font-family: 'Nexa'; font-weight: bold; color: #4682b4;")
        status_layout.addWidget(status)


        bill_label = QLabel(item.name.capitalize())
        bill_label.setStyleSheet("font-size: 22px; font-family: 'Nexa'; font-weight: bold; color: #4682b4;")

        row_frame.setObjectName(item.name)
        row_frame.setStyleSheet(f"QFrame#{item.name} {{padding: 5px; border-top: 6px ridge #7C0D0E; border-bottom: 2px ridge #0d1f3c; background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1, stop: 0 #0f0f0f, stop: 1 transparent);}}")

        status_frame.setObjectName(item.name)
        status_frame.setStyleSheet(f"QFrame#{item.name} {{padding: 5px; border-bottom: 1px ridge #7C0D0E; background:transparent;}}")


        bill_date = item.due_date.strftime("%B %d, %Y")
        date_label = QLabel(bill_date)
        date_label.setStyleSheet("font-family: 'Space Mono'; font-size: 22px; font-weight: bold; color: #4682b4")
        # date_label.setMaximumHeight(60)
        
        due = item.payment
        amount = QLabel(f"${due}")
        amount.setStyleSheet("font-size: 22px; font-family: 'Space Mono'; color: #d1d1d1;")
        # amount.setMaximumHeight(60)
        # amount.setMinimumWidth(80)
        


        row_blanket.addWidget(bill_label)
        row_blanket.addWidget(date_label, Qt.AlignCenter)
        row_blanket.addWidget(amount)


        # self.new_layout.addWidget(status_frame)
        self.reminders_layout.addWidget(self.new_frame, 1, Qt.AlignLeft)
        status_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        row_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        row_blanket.setAlignment(Qt.AlignTop)
        row_blanket.setContentsMargins(5, 5, 5, 5)
        row_blanket.setSpacing(15)
        # self.new_frame.setMinimumHeight(300)
        status_layout.setAlignment(Qt.AlignTop)
        status_layout.setContentsMargins(5, 5, 5, 5)
        status_layout.setSpacing(15)



    def open_overview(self):
        self.show_obligations()
        self.create_revenue_graph()
        self.obligation_layout.setSpacing(2)
        self.obligation_layout.setAlignment(Qt.AlignTop)



    def _update_gui(self, area:str, package = None):
        if area == 'overview':
            self.open_overview()
        elif area == 'reminders':
            self.set_bill_reminders()
        elif area == 'activity':
            self.fill_channel(package[0], package[1])
        elif area == 'forms':
            self.set_request_form_options()
        elif area == 'goal_entry':
            self.slide_out_goal_entry(package)
        elif area == 'progress':
            self.show_progress()
        else:
            print(f"Unknown area: {area}")


    def refresh_Overview_data(self, package):
        update_data = dl.update_overview(package)

        for l, v in self.overview_values.items():
            if l in update_data:
                v.setText(update_data[l])


    def show_obligations(self):


        self.monthly_frame.setObjectName('monthly')
        self.monthly_grid.setAlignment(Qt.AlignTop)
        self.monthly_grid.setSpacing(5) 
        self.monthly_grid.columnStretch(1)
        self.monthly_frame.setStyleSheet("QFrame#monthly {padding: 15px; border-bottom: 2px outset #d3a1c0; border-top: 6px outset #d3a1c0; border-radius: 6px;}")
    

        self.period_frame.setObjectName('period')
        self.period_frame.setStyleSheet("QFrame#period {padding: 15px; border-bottom: 2px outset #d3a1c0; border-radius: 6px;}")
        
        package = self.data_stream.retrieve_display_prep("overview")
        self.refresh_Overview_data(package)
        self.set_monthly_frame()
        self.set_period_frame()


    def set_monthly_frame(self):
        monthly_keys = ['total_projected_income', 'total_fixed_expenses', 'monthly_allocations', 'total_obligations', 'monthly_available_funds']

        monthly_label = QLabel('Monthly Breakdown')
        monthly_label.setStyleSheet(""" QLabel {color: #4682b4; background-color: transparent; font-size: 20.5px; font-family: 'Inter'; letter-spacing: 1px; }""")
        self.monthly_grid.addWidget(monthly_label, 0, 0)

        for i, key in enumerate(monthly_keys,start=1):
            if key in self.overview_values and key in self.overview_labels:
                label = self.overview_labels[key]
                value = self.overview_values[key]
                label.setStyleSheet(""" QLabel {color: #dddddd; background-color: transparent; font-size: 18px; font-family: 'Inter'; letter-spacing:2px;}""")
                value.setAlignment(Qt.AlignRight)
                value.setStyleSheet("QLabel {color: #D1D1D1; background-color: transparent;font-size: 18px; font-family: 'Space Mono'; font-weight: 'bold'; }")
                self.monthly_grid.addWidget(label, i + 1, 0)
                self.monthly_grid.addWidget(value, i + 1, 1)


        
    def set_period_frame(self):
        period_keys = ['period_income', 'period_allocations', 'period_obligations', 'spending_money', 'available_funds']
        monthly_keys = ['total_projected_income', 'total_fixed_expenses', 'monthly_allocations', 'total_obligations', 'monthly_available_funds']

        period_label = QLabel('Pay-Period Breakdown')
        period_label.setObjectName('period_label')
        period_label.setStyleSheet(""" QLabel#period_label {color: #4682b4; background-color: transparent; font-size: 20.5px; font-family: 'Inter'; font-weight: 'bold';}""")
        self.period_grid.addWidget(period_label, 0, 0)
        self.period_grid.setAlignment(Qt.AlignTop)

        for i, key in enumerate(period_keys):
            if key in self.overview_values and key in self.overview_labels:
                label = self.overview_labels[key]
                value = self.overview_values[key]
                label.setStyleSheet(""" QLabel {color: #dddddd; background-color: transparent; font-size: 18px; font-family: 'Inter'; letter-spacing: 2px;}""")
                value.setAlignment(Qt.AlignRight)
                value.setStyleSheet("QLabel {color: #D1D1D1; background-color: transparent;font-size: 18px; font-family: 'Space Mono'; font-weight: 'bold'; }")
                self.period_grid.addWidget(label, i + len(monthly_keys) + 2, 0)
                self.period_grid.addWidget(value, i + len(monthly_keys) + 2, 1)

 



    def position_form(self):    
        print("Positinoing form in the layout..........")
        full_width = self.response.width()
        full_height = self.response.height()
        pos = self.portal.mapToGlobal(QPoint(0, self.portal.height()))
        print(f"full height:{full_height}, full width:{full_width}")
        

        x = pos.x() -30
        y = pos.y() -80
        print(f" the final positino is x:{pos.y()} - y:{pos.y()}")
        self.forms_container.move(x, y)
        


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
        self.forms_container.setGeometry(0,0,0,0)
        self.forms_open = not self.forms_open



    def request(self, form_class):
        if hasattr(self, 'form') and self.form:
            self.form.deleteLater()
        self.form = form_class()
        
        self.t_form_layout.addWidget(self.form)
        self.form.request.connect(self.data_stream.receive_form_request)
    
    # Wait a moment for it to render, THEN position it
        QTimer.singleShot(10, lambda: self.position_form())

        if not self.forms_open:
            QTimer.singleShot(10, self.fade_in())
        else:
            self.close_form()



    def crossfade(self, outgoing, incoming, duration=100):
        from PySide6.QtCore import QParallelAnimationGroup
        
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
        
        # switch page at midpoin
        
        self._crossfade = group  # keep reference
        # incoming.setParent(outgoing.parent())
        group.start()
        self.forms_container.setAttribute(Qt.WA_TransparentForMouseEvents, False)
        self.forms_container.setStyleSheet("QFrame {background: #0e121b; border: 1px ridge #0f0f0f;}")
        self.forms_open = not self.forms_open
        self.forms_container.raise_()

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
        resize_animation.setEndValue(QSize(800, 500))
        resize_animation.setDuration(700)
        self.anim_group.addAnimation(resize_animation)

        self.anim_group.start()
        self.forms_container._fade_anim = anim # keep reference
        self.forms_container.setAttribute(Qt.WA_TransparentForMouseEvents, False)
        self.forms_container.setStyleSheet("QFrame {background: #0e121b; border: 1px ridge #0f0f0f;}")
        self.forms_open = not self.forms_open
        self.forms_container.raise_()
        self.forms_container.setGraphicsEffect(None)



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


    def set_request_form_options(self):
        from PySide6.QtWidgets import QMenu
        pos = self.portal_button.mapToGlobal(QPoint(0, self.portal_button.height()))
        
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


    def _apply_gradient_background(self):
        """Apply radial gradient background to the full page widget."""
        from PySide6.QtGui import QPalette, QBrush, QRadialGradient, QColor
        center = QPoint(self.width() / 2, 
                        self.height() / 2)
        radius = max(self.width() +200, self.height())
        
        gradient = QRadialGradient(center, radius)
        gradient.setColorAt(0, QColor(255, 255, 200, 80))  # warm glow
        gradient.setColorAt(1, QColor(0, 0, 0, 0))  # fade to transparent
        
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(gradient))
        self.skyline.setAutoFillBackground(True)
        self.skyline.setPalette(palette)




    def pulse(self):
        self.animation = QPropertyAnimation(self, b"geometry")
        self.animation.setDuration(300)  # total time in ms
        self.animation.setEasingCurve(QEasingCurve.OutQuad)
        
        # Get current geometry
        rect = self.portal.geometry()
        # Define expanded geometry (pulse outward)
        expanded = QRect(rect.x() - 5, rect.y() - 5,
                         rect.width() + 10, rect.height() + 10)

        # Animate to expanded size
        self.animation.stop()
        self.animation.setStartValue(rect)
        self.animation.setKeyValueAt(0.5, expanded)  # halfway point
        self.animation.setEndValue(rect)  # back to original
        QTimer.singleShot(1000, lambda: self.animation.start())


    def send_gesture(self, target, level):
        print(f"{__name__} gesture received -- {level}")
        if target:
            QTimer.singleShot(8000, lambda: self.request_attention(self.response, level, parent = self))

    def request_attention(self, widget, gesture ,parent = None):
        print("requestin attention for : ")
        print(widget.objectName())
        # Trigger subtle sound on navigation
        # if self.success_sound.status() == QSoundEffect.Ready:
        #     self.success_sound.play()
        
        # Initialize and attach the UI Beacon to the first critical input
        if not self.beacon:
            print(f"no beacon is set... setting becaton to {widget.objectName()}")
            # Re-parenting to account_page so it draws over it
            self.beacon = PulsingBeacon(self.response.viewport(), gesture=gesture, parent=self) 
        self.beacon.reposition()
        self.beacon.raise_()
        self.beacon.start()


class ResizableFrame(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMouseTracking(True)
        self.resize_margin = 8
        self.resizing = False

    def mousePressEvent(self, event):
        if event.pos().x() > self.width() - self.resize_margin:
            self.resizing = True
            self.drag_start = event.globalPos()
            self.start_size = self.size()

    def mouseMoveEvent(self, event):
        if self.resizing:
            delta = event.globalPos() - self.drag_start
            self.resize(self.start_size.width() + delta.x(),
                        self.start_size.height() + delta.y())

    def mouseReleaseEvent(self, event):
        self.resizing = False


