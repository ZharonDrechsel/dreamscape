#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0

import locale
from datetime import datetime
locale.setlocale(locale.LC_ALL, '')

from PySide6.QtWidgets import (QVBoxLayout, QHBoxLayout, QWidget, QPushButton,QFrame, QGridLayout, 
                               QLineEdit, QLabel, QSpacerItem, QSizePolicy, QGraphicsOpacityEffect,
                               QTextEdit)


from PySide6.QtCore import  (QRect, QEasingCurve, QParallelAnimationGroup, QTimer, QPropertyAnimation, Qt, QPoint)


# ------------------------------ Local Imports ------------------ --------------

from ..ritualUI import RitualUI 
from ..skyline import SkyLine # type: ignore

from .graphs.budget_performance import (FixedCategoryGraph, Spending, GoalProgress)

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
        self.data_stream = data_stream   # data manager for all data access and management across the application
        self.file_cabinet = self.data_stream.file_manager.file_cabinet
        self.comm = system.communications
        self.controller = controller

        self.skyline = SkyLine(data_stream)
        self.analyst_panel = RitualUI()  # layout for the interactvive text editor panel

        self.skyline.set_header_content()

        income = self.data_stream.request_total_incomes()
        expense = self.data_stream.request_total_expenses()

        self.current_index = 0 # for typewriter effect in system messages



        ## _____________________ Layouts and Widget Set-Up _____________________


        # ---- Page and sectiont layouts ---------

        self.page_layout = QVBoxLayout()        # Full vertical page layout
        self.layout_area = QHBoxLayout()        # Top section
        self.overview_layout = QVBoxLayout()    # Left Vertical for overview
        self.reminders_layout = QVBoxLayout()   # Right side vertical  - reminders and activity
        self.v_layout = QVBoxLayout()           # inner layout for hover labels on pie
        self.obligation_layout = QVBoxLayout()  # why do I have so many 
        self.utility_layout = QHBoxLayout()     # bottom layout horizontal 

        # self.comm_layout = QVBoxLayout() # layout for the communications panel on the right
        
        # --------- Utility Layouts ----------
        
        self.tester = QVBoxLayout()         # I think forthe forms

        self.graph_layout = QVBoxLayout()       # vertical layout for pie chart canvasss
        self.graph_shelf = QHBoxLayout()        # layout for pie chart canvass
        self.response_layout = QHBoxLayout()    # layout for text query


        # ------ Widgets and Componenets --------

        self.hover_label = QLabel("")
        self.form = None    # placeholder for dynamic form display
        

        self.obligation_frame = QFrame()
        self.obligation_signal = QFrame()   # I think for a button or shape
        
        
        self.graph_widget = QFrame()        # widget for hover labels
        self.reminder_widget = QWidget()
        self.goal_update_card = QFrame()
        self.overview_widget = QFrame()
        


        # -------- Custom Widgets -----------

        
        self.spending = Spending()
        self.progress_bar = GoalProgress(data = self.data_stream)
        self.budget_performance = FixedCategoryGraph(income, expense)

        self.goal_form = GoalUdateRequest()
        allocation_form = AllocationCreationForm()
        # balance_update_form = AccountBalanceUpdateForm()
        self.transaction_form = NewTransactionEntryRequest()

        self.home_env = LivingRoomEnvironment()
        self.activity = ActivityWindow(data = self.data_stream)

        self.entry = self.home_env.interaction_window
        self.response = self.home_env.response_info

        

        # ----------- Prepare Layouts --------

        self.setLayout(self.page_layout)
        self.overview_widget.setLayout(self.overview_layout)
        self.reminder_widget.setLayout(self.reminders_layout)
        #   --------------------------------------------------
        self.portal_widget = QWidget()
        self.portal_layout = QVBoxLayout()
        
        self.portal = QFrame()
        self.portal_button_layout = QHBoxLayout()
        
        # self.portal_widget.setLayout(self.portal_layout)
        # self.portal_layout.addWidget(self.portal)
        # self.portal_layout.setAlignment(Qt.AlignTop)
        from PySide6.QtGui import QFont
        font = QFont("Public Sans",pointSize= 16, weight=1)
        self.portal_button = QPushButton("Request Forms")
        # self.portal_button.setFont(font)

        self.portal_button.setStyleSheet("""QPushButton {font-size: 16px; border: none; foreground: "#a1a1a1";}""")
        self.portal_button_layout.addWidget(self.portal_button)
        self.portal.setLayout(self.portal_button_layout)
        self.response.setObjectName('living_room')
        # self.portal.setMaximumWidth(50)
        self.portal.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Minimum)
        self.portal_button_layout.setAlignment(Qt.AlignCenter)
        self.portal.setStyleSheet("""QFrame { border-left:2px inset #120d1a; border-right: 3px outset #120d1a; border-top: 3px outset #120d1a; border-bottom: 3px outset #120d1a; border-radius: 5px;}""")
        self.portal_button_layout.setContentsMargins(10, 0, 0, 0)
        self.portal_button_layout.setSpacing(10)

        self.structure_page()
        self.build_framework()
        self.fill_environment()
        self.set_bill_reminders()
        self.reminders_layout.addWidget(self.activity)
        self.open_overview()
        
        
        self.home_env.send.connect(self.data_stream.send_message)
        self.skyline.goal_request.connect(self.slide_out_goal_entry)
        self.portal_button.clicked.connect(self.set_request_form_options)
        self.data_stream.page_display.connect(self.display_system_message)

        # self.response.setHtml(message.homepage_text)
        
        #  --------------------- Interactive Forms and Panels -------------------

        self.forms_container = QFrame()
        self.t_form_layout = QHBoxLayout() # layout for the form
        v_form_layout = QVBoxLayout() # layout for expansion
        self.t_form_layout.setAlignment(Qt.AlignRight | Qt.AlignBottom)
        v_form_layout.addLayout(self.t_form_layout)

        self.forms_container.setLayout(v_form_layout)
        self.forms_container.setParent(self)
        self.forms_container.setAttribute(Qt.WA_TransparentForMouseEvents, True)
        
        # self.forms_container.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        self.forms_container.setMaximumHeight(350)

        self.entry.setStyleSheet("QLineEdit {font-size: 20px; background-color: #0f0f0f; border: 3px outset #0d1f3c; border-radius: 3px}")
        self.response.setStyleSheet("""
        QTextBrowser#living_room {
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
        stop:1 transparent
    );
""")
        self.response.setMaximumHeight(350)
        self.graph.setAttribute(Qt.WA_TranslucentBackground, True)
        self.graph.setAutoFillBackground(False)


        self.graph_widget.setLayout(self.graph_shelf)
        self.graph_widget.setObjectName("graphs")
        self.graph_widget.setStyleSheet("QFrame#graphs {border-top: 6px ridge #0d1f3c; border-radius: 6px; padding: 2px;}")
        self.reminder_widget.setObjectName("reminders")
        self.reminder_widget.setStyleSheet("QWidget#reminders {border-top: 6px outset #d3a1c0; border-bottom: 2px outset #d3a1c0; border-radius: 6px; padding: 2px;}")
        
        # self._apply_gradient_background()
        # self.reminder_widget.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        # self.spending.hover_detected.connect(self.update_hover_display)

    def update_hover_display(self, account):
        print(f" received account {account} from the hover event")
        self.hover_label.setStyleSheet("font-family: Inter; font-size: 12px; color: 0ffffff;")
        if self.data_stream.file_manager.file_cabinet.accounts_folder['accounts']:
            print("foud accounts files...............")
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

        QTimer.singleShot(10, lambda: self.start_typing())

    
    def start_typing(self):
        """Start the typewriter effect."""
        self.timer.start(23)  # Set the interval (50ms per character)


    def update_text(self, text):
        """Update the label with the next character."""
        if self.current_index < len(text):
            self.response.setText(text[:self.current_index])
            self.current_index += 1
        else:
            self.timer.stop()  # Stop the timer when the text is fully displayed



    def structure_page(self):

        """Fill the external layout structure, the main frame"""
        self.page_layout.addWidget(self.skyline)
        # self.page_layout.addItem(self.top_spacer)
        self.page_layout.addLayout(self.layout_area, 2) 
        
        self.page_layout.addLayout(self.utility_layout)
        self.page_layout.addStretch()
        
        self.page_layout.addStretch()
        self.page_layout.addStretch()
        

    def fill_environment(self):
        """ Fill internal layouts with widgets and displays"""
        
        self.response_layout = QHBoxLayout()
        
        self.utility_layout.addStretch()
        self.utility_layout.addWidget(self.entry)
        self.utility_layout.addStretch()
        
        self.tester.addStretch()
        self.utility_layout.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
        self.entry.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        # self.layout_area.addWidget(self.portal)
        self.layout_area.addLayout(self.obligation_layout, 1)
        if self.spending.canvass:
            self.graph_shelf.addWidget(self.spending.canvass)
        
        self.response_layout.addWidget(self.response)
        self.v_layout.addWidget(self.portal,  0)
        # self.v_layout.addWidget(self.hover_label)
        self.v_layout.addWidget(self.graph_widget)
        self.v_layout.addLayout(self.response_layout)
        self.layout_area.addLayout(self.v_layout, 2)
        self.response_layout.setAlignment(Qt.AlignCenter)
        self.v_layout.setAlignment(Qt.AlignTop)
        
        
        self.layout_area.addWidget(self.reminder_widget, 1)
        self.layout_area.addStretch()
        
        
    def build_framework(self):
        self.overview_layout.setContentsMargins(5, 5, 5, 5)
        self.overview_layout.setSpacing(3)

        self.overview_layout.setAlignment(Qt.AlignTop)
        self.overview_layout.setAlignment(Qt.AlignLeft)

        self.layout_area.setContentsMargins(10, 8, 10, 8)
        self.layout_area.setSpacing(15)


        self.utility_layout.setAlignment(Qt.AlignCenter)
        self.utility_layout.setContentsMargins(5, 5, 5, 5)
        self.utility_layout.setSpacing(3)

        self.reminders_layout.setContentsMargins(3, 3, 3, 3)
        self.reminders_layout.setSpacing(2)  
        
        self.activity.setMaximumHeight(300)
        self.graph_layout.setAlignment(Qt.AlignTop)
        self.layout_area.setAlignment(Qt.AlignTop)
        

        self.request_form_button = QPushButton("Requests")
        self.request_form_button.setStyleSheet(""" QPushButton {color: steelblue; background-color: #0f0f0f; font-size: 20px;}""")
        self.overview_widget.setObjectName('overview')
        self.overview_widget.setStyleSheet(""" QFrame#overview {padding: 15px; border-top: 6px ridge #0d1f3c; border-radius: 6px;} """)

        self.tester.setAlignment(Qt.AlignTop)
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

        
    def set_goal_entry_form(self):
        self.goal_update_card.setObjectName("GoalUpdate")
        # card.setFrameStyle(QFrame.StyledPanel | QFrame.Sunken)
        self.goal_update_card.setStyleSheet("""
#GoalUpdate {
    background-color: #0f0f0f;
    border-radius: 8px;
    border: 5px groove;
                        border-color: #444c57; /* golden shimmer */
    padding: 12px;
    margin: 6px;
                        ;
}
""")
        container = QVBoxLayout()
        self.goal_update_card.setLayout(container) ## card to hold label and amount
        self.goal_update_card.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        container.setAlignment(Qt.AlignCenter)
        
        label = QLabel('New Goal')
        label.setAlignment(Qt.AlignCenter)
        self.set_label_style(label)
        goal_entry = QLineEdit()
        goal_entry.setText('0.00')
        goal_entry.setAlignment(Qt.AlignCenter)


    def create_revenue_graph(self):
        self.graph = self.budget_performance.canvass
        self.graph_layout.addWidget(self.graph)
        self.graph.setMaximumHeight(100)
        self.graph.setMaximumWidth(900)
        self.graph.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)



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
        # day = next_item.due_date.day
        # for item in self.data_stream.file_manager.file_cabinet.expenses_folder['monthly_bills']:
        #     if item.due_date.day <= (day + 7):
        #         second_item  = item
        #         self.load_bill_reminder(second_item)

        else: next_item = None

        
    
    def load_bill_reminder(self, item):
        print('Attempting to load the bills reminder......')
        row_frame = QFrame()
        row_blanket = QHBoxLayout()
        a_seperator = QFrame()
        b_seperator = QFrame()
        c_seperator = QFrame()
        
        row_frame.setLayout(row_blanket)


        a_seperator.setFrameShape(QFrame.VLine)
        a_seperator.setLineWidth(2)
        b_seperator.setFrameShape(QFrame.VLine)
        b_seperator.setLineWidth(2)
        c_seperator.setFrameShape(QFrame.VLine)
        c_seperator.setLineWidth(2)


        bill_label = QLabel(item.name)
        bill_label.setStyleSheet("font-family: 'Public Sans'; font-size: 20px; font-weight: 'bold'; color: #4682b4; ")

        row_frame.setObjectName(item.name)
        row_frame.setStyleSheet(f"QFrame#{item.name} {{padding: 24px; border-top: 6px ridge #7C0D0E; border-bottom: 2px ridge #0d1f3c; background: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1, stop: 0 #0f0f0f, stop: 1 transparent);}}")

        bill_date = item.due_date.strftime("%B %d, %Y")
        date_label = QLabel(bill_date)
        date_label.setStyleSheet("font-family: 'Space Mono'; font-size: 18px; font-weight: bold; color: #4682b4")
        date_label.setMaximumHeight(60)
        
        due = item.payment
        amount = QLabel(f"${due}")
        amount.setStyleSheet("font-size: 18px; font-family: 'Space Mono'; color: gold;")
        amount.setMaximumHeight(60)
        amount.setMinimumWidth(80)
        
        status = QLabel(f"${item.status}")
        status.setStyleSheet("font-size: 18px; font-family: 'Public Sans'; font-weight: bold; color: gold;")
        status.setMaximumHeight(60)
        status.setMinimumWidth(80)

        row_blanket.addWidget(bill_label)
        row_blanket.addWidget(date_label)
        row_blanket.addWidget(amount)
        row_blanket.addWidget(status)

        self.reminders_layout.addWidget(row_frame)
        row_blanket.setAlignment(Qt.AlignTop)
        row_blanket.setContentsMargins(5, 5, 5, 5)
        row_blanket.setSpacing(15)



    def open_overview(self):
        self.obligation_layout.setSpacing(2)
        self.show_obligations()
        self.obligation_layout.setAlignment(Qt.AlignTop)
        self.create_revenue_graph()


    # def get_expected_income(self):
    #     pay_amount_layout = QHBoxLayout()
    #     pay_amount_frame = QFrame()
    #     pay_amount_signal = QFrame()
    #     weekly_income_label = QLabel("Your expected income")

    #     pay_amount_frame.setLayout(pay_amount_layout)
    #     self.overview_layout.addWidget(pay_amount_frame)


    #     # self.savings_lavel = QLabel("Savings Progress:")
    #     # self.savings_lavel.setStyleSheet(""" QLabel {color: #D1D1D1; font-size: 16px;} """)
    #     # weekly_income_label = QLabel("Your expected income")
    #     weekly_income_label.setStyleSheet("QLabel {color: #D1D1D1; font-size: 24px; font-family: 'Georgia'; font-weight: 'bold'; letter-spacing: 1px;  }")

    #     weekly_salary = comp.get_income_amount(self.data_stream.file_manager.file_cabinet.income_folder['income'])

    #     pay_amount = QLabel(f"${weekly_salary:,.2f}")
    #     pay_amount.setStyleSheet("QLabel {color: #D1D1D1; font-size: 24px; font-family: 'Georgia'; font-weight: 'bold'; letter-spacing: 1px;  }")
        
    #     pay_amount_signal.setObjectName('pay')
    #     pay_amount_signal.setStyleSheet("QFrame#pay {background-color: green; border: 6px solid green; border-radius: 6px;}")
        
    #     total_projected_incomes = comp.total_projected_income(self.data_stream.file_manager.file_cabinet.income_folder['income'])
    #     total = QLabel(f"${total_projected_incomes:,.2f}")
    #     total.setStyleSheet("QLabel {color: #D1D1D1; font-size: 24px; font-family: 'Georgia'; font-weight: 'bold'; letter-spacing: 1px;  }")

    #     pay_amount_layout.addWidget(pay_amount_signal)
    #     pay_amount_layout.addWidget(weekly_income_label)
    #     pay_amount_layout.addWidget(pay_amount)
    #     pay_amount_signal.setMaximumSize(14, 14)
    #     pay_amount_signal.setMinimumSize(14, 14)
    #     pay_amount_layout.setAlignment(Qt.AlignTop)
    #     pay_amount_layout.setAlignment(Qt.AlignLeft)
    #     pay_amount_layout.setContentsMargins(5, 5, 5, 5)
    #     pay_amount_layout.setSpacing(10)

    # def total_obligations_and_spending(self):
    #     complete_expense_frame = QFrame()
    #     complete_expense_layout = QHBoxLayout()
    #     complete_expense_signal = QFrame()
    #     complete_expense_label = QLabel('Your pay-period obligatons')

        
        
    #     complete_expense_frame.setLayout(complete_expense_layout)
    #     self.overview_layout.addWidget(complete_expense_frame)

    #     complete_expense_signal.setMaximumSize(14, 14)
    #     complete_expense_signal.setMinimumSize(14, 14)
    #     complete_expense_signal.setObjectName('totals')
    #     complete_expense_signal.setStyleSheet("QFrame#totals {background-color: green; border: 6px solid green; border-radius: 6px;}")

    #     complete_expense_label.setStyleSheet(""" QLabel {color: #D1D1D1; font-size: 24px; font-family: 'Georgia'; font-weight: 'bold'; letter-spacing: 1px; }""")
        
    #     total_espenses = comp.allocated_expenses(variable  = self.data_stream.file_manager.file_cabinet.budget_folder['allocations'], periods = 4)
    #     total = QLabel(f"${total_espenses:,.2f}")
    #     total.setStyleSheet("QLabel {color: #D1D1D1; font-size: 24px; font-family: 'Georgia'; font-weight: 'bold'; letter-spacing: 1px;  }")
    #     total.setAlignment(Qt.AlignRight)
    #     complete_expense_layout.addWidget(complete_expense_signal)
    #     complete_expense_layout.addWidget(complete_expense_label)
    #     complete_expense_layout.addWidget(total)
        
    #     complete_expense_layout.setAlignment(Qt.AlignTop)
    #     complete_expense_layout.setAlignment(Qt.AlignTop)
    #     complete_expense_layout.setContentsMargins(5, 5, 5, 5)
    #     complete_expense_layout.setSpacing(10)


    # def get_period_expenses(self):
    #     variable_expense_frame = QFrame()
    #     variable_expense_layout = QHBoxLayout()
    #     variable_expense_signal = QFrame()
    #     variable_expense_label = QLabel('Your pay-period obligatons')


        
    #     variable_expense_frame.setLayout(variable_expense_layout)
    #     self.overview_layout.addWidget(variable_expense_frame)

    #     variable_expense_signal.setMaximumSize(14, 14)
    #     variable_expense_signal.setMinimumSize(14, 14)
    #     variable_expense_signal.setObjectName('variable')
    #     variable_expense_signal.setStyleSheet("QFrame#variable {background-color: green; border: 6px solid green; border-radius: 6px;}")

    #     variable_expense_label.setStyleSheet(""" QLabel {color: #D1D1D1; font-size: 24px; font-family: 'Georgia'; font-weight: 'bold'; letter-spacing: 1px; }""")
        
    #     total_espenses = comp.allocated_expenses(variable  = self.data_stream.file_manager.file_cabinet.budget_folder['allocations'], split = 4)
    #     total = QLabel(f"${total_espenses:,.2f}")
    #     total.setStyleSheet("QLabel {color: #D1D1D1; font-size: 24px; font-family: 'Georgia'; font-weight: 'bold'; letter-spacing: 1px;  }")
    #     total.setAlignment(Qt.AlignRight)
    #     variable_expense_layout.addWidget(variable_expense_signal)
    #     variable_expense_layout.addWidget(variable_expense_label)
    #     variable_expense_layout.addWidget(total)
        
    #     variable_expense_layout.setAlignment(Qt.AlignTop)
    #     variable_expense_layout.setAlignment(Qt.AlignTop)
    #     variable_expense_layout.setContentsMargins(5, 5, 5, 5)
    #     variable_expense_layout.setSpacing(10)

    #     self.forms_container.setGeometry(0,0,0,0)

    def show_obligations(self):
        
        obligation_label = QLabel('Your pay-period obligatons')
        monthly_grid = QGridLayout()
        monthly_frame = QFrame()
        
        self.obligation_layout.addWidget(monthly_frame)
        monthly_frame.setLayout(monthly_grid)
        

        bills = self.data_stream.file_manager.file_cabinet.expenses_folder['monthly_bills']
        allocations = self.data_stream.file_manager.file_cabinet.budget_folder['allocations']
        incomes = self.data_stream.file_manager.file_cabinet.income_folder['income']

        monthly_keys = ['total_projected_incomes', 'total_fixed_label', 'monthly_allocations', 'total_obligations', 'monthly_available_funds']
        period_keys = ['period_income', 'period_allocations', 'period_obligations', 'spending_money']
        overview_map = {
            'total_obligations': QLabel("$0.00"),
            'total_fixed_label': QLabel("$0.00"),
            'monthly_allocations': QLabel("$0.00"),
            'monthly_available_funds': QLabel("$0.00"),
            'period_allocations': QLabel("$0.00"),
            'total_projected_incomes': QLabel("$0.00"),
            'period_income': QLabel("$0.00"), 
            'spending_money': QLabel("$0.00"),
            'period_obligations': QLabel("$0.00")
        }

        labels_map = {
            'total_obligations': QLabel('Total Obligations'),
            'total_fixed_label': QLabel('Fixed Expenses'),
            'monthly_allocations': QLabel('Monthly Spending'),
            'monthly_available_funds': QLabel('Availble Funds'),
            'period_allocations': QLabel('Period Allocations'),
            'total_projected_incomes': QLabel('Projected Income'),
            'period_income': QLabel('Projected Income for the Period'),
            'spending_money': QLabel('Availible Spending'),
            'period_obligations': QLabel('Period Expenses')
        }
    
        obligation_label.setStyleSheet(""" QLabel {color: #D1D1D1; background-color: transparent; font-size: 26px; font-family: 'Public Sans'; font-weight: 'bold'; letter-spacing:2px; }""")
        
        overview_map['total_projected_incomes'].setText(f"${comp.total_projected_income(incomes):,.2f}")
        overview_map['total_fixed_label'].setText(f"${comp.total_fixed_expenses(bills):,.2f}")
        overview_map['total_obligations'].setText(f"${comp.total_obligations(fixed= bills, variable = allocations):,.2f}")
        overview_map['monthly_allocations'].setText(f"${comp.total_variable_expenses(allocations):,.2f}")
        overview_map['monthly_available_funds'].setText(f"${comp.total_projected_income(incomes) - comp.total_obligations(fixed= bills, variable = allocations):,.2f}")

        overview_map['period_allocations'].setText(f"${comp.allocated_expenses(variable  = allocations, periods = 4):,.2f}")
        overview_map['period_income'].setText(f"${incomes[0].net_amount:,.2f}") if incomes else overview_map['period_income'].setText("0.00")
        overview_map['period_obligations'].setText(f"${comp.allocated_expenses(fixed = bills, periods=4) + comp.allocated_expenses(variable  = allocations, periods = 4):,.2f}")
        overview_map['spending_money'].setText(f"${incomes[0].net_amount - (comp.allocated_expenses(fixed = bills, periods=4) + comp.allocated_expenses(variable  = allocations, periods = 4)):,.2f}") if incomes else overview_map['period_income'].setText("0.00") 
        # overview_map['available_funds'].setText(f"${comp.available_funds(total_income, total_obligations):,.2f}")
        
        monthly_label = QLabel('Monthly Breakdown')
        monthly_label.setStyleSheet(""" QLabel {color: #4682b4; background-color: transparent; font-size: 26px; font-family: 'Nexa'; font-weight: 'bold'; letter-spacing: 2px; }""")
        monthly_grid.addWidget(monthly_label, 0, 0)

        monthly_obligations_lable = QLabel(f'Monthly Obligations')
        monthly_obligations_lable.setObjectName('monthly_obligations')
        monthly_obligations_lable.setStyleSheet(""" QLabel#monthly_obligations {color: #D1D1D1; background-color: transparent; font-size: 20px; font-family: 'Nexa'; font-weight: 'bold'; letter-spacing: 2px; }""")    
        monthly_grid.addWidget(monthly_obligations_lable, 1, 0)

        monthly_grid.setSpacing(5) 
        monthly_grid.columnStretch(1)

        monthly_grid.setAlignment(Qt.AlignTop)
        monthly_frame.setObjectName('monthly')
        monthly_frame.setStyleSheet("QFrame#monthly {padding: 15px; border-bottom: 2px outset #d3a1c0; border-top: 6px outset #d3a1c0; border-radius: 6px;}")
        monthly_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)#2px ridge #0d1f3c  #0d1f3c
    

        for i, key in enumerate(monthly_keys,start=1):
            if key in overview_map and key in labels_map:
                label = labels_map[key]
                value = overview_map[key]
                label.setStyleSheet(""" QLabel {color: #D1D1D1; background-color: transparent; font-size: 20px; font-family: 'Nexa'; font-weight: 'bold'; letter-spacing: 2px; }""")
                value.setAlignment(Qt.AlignRight)
                value.setStyleSheet("QLabel {color: #D1D1D1; background-color: transparent;font-size: 20px; font-family: 'Space Mono'; font-weight: 'bold'; letter-spacing: 2px;  }")
                monthly_grid.addWidget(label, i + 1, 0)
                monthly_grid.addWidget(value, i + 1, 1)


        period_frame = QFrame()
        period_grid = QGridLayout()
        period_frame.setLayout(period_grid)
        self.obligation_layout.addWidget(period_frame)
        period_frame.setObjectName('period')
        period_frame.setStyleSheet("QFrame#period {padding: 15px; border-bottom: 2px outset #d3a1c0; border-radius: 6px;}")
        period_label = QLabel('Pay-Period Breakdown')
        period_label.setObjectName('period_label')
        period_label.setStyleSheet(""" QLabel#period_label {color: #4682b4; background-color: transparent; font-size: 26px; font-family: 'Nexa'; font-weight: 'bold'; letter-spacing: 2px; }""")
        period_grid.addWidget(period_label, 0, 0)
        period_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)
        period_grid.setAlignment(Qt.AlignTop)

        for i, key in enumerate(period_keys):
            if key in overview_map and key in labels_map:
                label = labels_map[key]
                value = overview_map[key]
                label.setStyleSheet(""" QLabel {color: #D1D1D1; background-color: transparent; font-size: 20px; font-family: 'Nexa'; font-weight: 'bold'; letter-spacing: 2px; }""")
                value.setAlignment(Qt.AlignRight)
                value.setStyleSheet("QLabel {color: #D1D1D1; background-color: transparent;font-size: 20px; font-family: 'Space Mono'; font-weight: 'bold'; letter-spacing: 2px;  }")
                period_grid.addWidget(label, i + len(monthly_keys) + 2, 0)
                period_grid.addWidget(value, i + len(monthly_keys) + 2, 1)

 
    def get_period_overview(self):
        period_frame = QFrame()
        period_grid = QGridLayout()
        period_frame.setLayout(period_grid)
        self.obligation_layout.addWidget(period_frame, 1)
        period_frame.setObjectName('period')
        period_frame.setStyleSheet("QFrame#period {padding: 15px; border-bottom: 2px outset #0d1f3c; border-radius: 6px;}")
        period_label = QLabel('Pay-Period Breakdown')
        period_label.setObjectName('period_label')
        period_label.setStyleSheet(""" QLabel#period_label {color: #4682b4; background-color: transparent; font-size: 26px; font-family: 'Nexa'; font-weight: 'bold'; letter-spacing: 2px; }""")
        period_grid.addWidget(period_label, 0, 0)
        period_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Fixed)

        bills = self.data_stream.file_manager.file_cabinet.expenses_folder['monthly_bills']
        allocations = self.data_stream.file_manager.file_cabinet.budget_folder['allocations']
        incomes = self.data_stream.file_manager.file_cabinet.income_folder['income']


  
        if not allocations:
            period_allocations = 0.00
        else:
            period_allocations = comp.allocated_expenses(variable  = allocations, periods = 4)
        if not bills:
            fixed = 0.00
        else:
            fixed = comp.total_fixed_expenses(bills)
        if not incomes:
            total_income = 0.00
        else:
            total_income = comp.total_projected_income(incomes)
        if not allocations or not bills:
            total_obligations = 0.00
        else:
            total_obligations = comp.total_obligations(fixed= bills, variable = allocations)
        
        period_ob_amount = QLabel(f"${fixed + period_allocations:,.2f}")
        availible_funds = QLabel(f"${comp.available_funds(total_income, total_obligations):,.2f}")
        period_ob_amount.setAlignment(Qt.AlignRight)
        period_ob_amount.setStyleSheet("QLabel {color: #D1D1D1; background-color: transparent;font-size: 20px; font-family: 'Space Mono'; font-weight: 'bold'; letter-spacing: 2px;  }")


        funds_label = QLabel(f"Availible Period Funds")
        funds_label.setStyleSheet("QLabel {color: #D1D1D1; background-color: transparent;font-size: 20px; font-family: 'Nexa'; font-weight: 'bold'; letter-spacing: 2px;  }")   
        
        period_ob_label = QLabel(f"Pay-Period Obligations")
        period_ob_label.setObjectName('period_obligations')
        period_ob_label.setStyleSheet("QLabel#period_obligations {color: #D1D1D1; background-color: transparent;font-size: 20px; font-family: 'Nexa'; font-weight: 'bold'; letter-spacing: 2px;  }")
        period_grid.addWidget(period_ob_label, 1, 0)
        period_grid.addWidget(period_ob_amount, 1, 1)

        
        
        availible_funds.setAlignment(Qt.AlignRight)
        availible_funds.setStyleSheet("QLabel {color: #D1D1D1; background-color: transparent;font-size: 20px; font-family: 'Space Mono'; font-weight: 'bold'; letter-spacing: 2px;  }")

        
        availible_funds_label = QLabel(f"Availible Period Funds")
        availible_funds_label.setStyleSheet("QLabel {color: #D1D1D1; background-color: transparent;font-size: 20px; font-family: 'Nexa'; font-weight: 'bold'; letter-spacing: 2px;  }")
        
        period_grid.addWidget(availible_funds_label, 2, 0)
        period_grid.addWidget(availible_funds, 2, 1)
        period_grid.setSpacing(5)
        period_grid.columnStretch(1)
        period_grid.setAlignment(Qt.AlignTop)
        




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
        # self.forms_container.setGeometry(0,0,0,0)

    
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
        self.animation.start()


    def send_gesture(self, gesture):
        if gesture:
            self.pulse()