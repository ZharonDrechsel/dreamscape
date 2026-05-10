#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.1



from PySide6.QtWidgets import  QVBoxLayout, QWidget, QLabel, QGridLayout, QFrame, QStackedLayout
from PySide6.QtWidgets import  QHBoxLayout, QTextEdit
from PySide6.QtCore import Qt, QRect, QEasingCurve
from PySide6.QtCore import  QPropertyAnimation,Signal
from PySide6.QtGui import QFontDatabase, Qt
from PySide6.QtWidgets import  QSizePolicy
from .gui.components.horizon import HorizonWindow
from  PySide6.QtCore import QTimer
                                                    



class SkyLine(QFrame):

    """
    SkyLine represents the top section of the application UI, including the header and horizon panel.
    It displays account balances and provides a dropdown forecast panel for financial insights.
    Designed to be integrated into the main application window as a modular, emotionally resonant component.


    Methods
    -------
    __init__()
        Initializes the SkyLine widget, sets up layouts, and populates account information.

    Attributes
    ----------
    horizon_expanded : bool
        Class Level atribute - Tracks the state of the horizon panel for animation.
    horizon_frame : QFrame
        `Container for the dropdown forecast panel
    horizon_layout : QVBoxLayout
        Layout for the dropdown forecast panel.
    forecast_frame : QFrame
        Container for forecast information.
    forecast_layout : QVBoxLayout
        Layout for the forecast frame.
    balance_frame : QFrame
        Frame for holding the balances layout and all the labels.
    balance_layout : QHBoxLayout
        Layout for the balance frame.
    sky_widget : QFrame
        Container for the balance layout to display amounts.
    sky_layout : QHBoxLayout
        Layout for the sky widget to hold the balance layout.
    landscape_layout : QHBoxLayout
        Layout for the horizontal arrangement of the horizon panel.

    Data Maps
    ---------
    amount__map : dict
        Maps account types to their corresponding QLabel widgets for amounts.
    account_map : dict
        Maps account types to their corresponding QLabel widgets for labels.
    button_map : dict
        Maps button types to their corresponding QPushButton widgets.
    """

    
    horizon_expanded = True # Track the state of the horizon panel for animation
    goal_request = Signal(bool)

    def on_start(self, flag):
        print("Header received start:", flag)
    
    
    
    def __init__(self, data_manager = None, current_datetime = None):

        super().__init__()

        # font_id = QFontDatabase.addApplicationFont(r"fin_app\core\fonts\Lora-VariableFont_wght.ttf")
        # font_families = QFontDatabase.applicationFontFamilies(font_id)


        
        # >>>>>>>>>>>>>>>>>>>>>>>>>>> Daata Stream Instance <<<<<<<<<<<<<<<<<<<<<<<<<<<
        print(f"SKYLINE CREATED: {id(self)}")  # Print memory address
        self.data_stream = data_manager if data_manager else None ## data manager instance for data access and notifications

        # <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

        self.data_stream.active.connect(self.on_start) 

        self.skyline_layout = QVBoxLayout() # layout for the entire page
        self.horizon_frame = HorizonWindow() # Class import from horizon.py, dropdown forecast panel
        self.header_frame = QWidget() # container for the header layout, account labels   
        self.header_layout = QHBoxLayout() # layout for the header frame
        self.forecast_button_layout = QHBoxLayout() # layout for the forecast button
        self.analyst_panel_widget = QWidget() # container for the analyst panel layout
        self.balance_widget = QFrame() #  container for the balance layout to display amounts
        self.balance_layout = QHBoxLayout() # layout for the sky widget to hold the balance layout  
        # self.account_labels_layout = QGridLayout() # layout for the account labels in the header frame
        self.balance_card_layout = QGridLayout() # layout for the balance frame
        # self.balance_layout = QHBoxLayout()
        self.test_layout = QStackedLayout() # test layout for debugging
        self.notifcation_panel = QFrame()
        self.notifcation_panel_layout = QVBoxLayout()
        # self.notifcation_panel.setLayout(self.notifcation_panel_layout)
        self.planning_layout=QHBoxLayout()
        self.planning_grid = QGridLayout()
        # self.planning_widget = QFrame()
        # self.planning_widget.setLayout(self.planning_layout)
        # horizon_geometry = self.horizon_frame.geometry()
        # self.horizon_frame.setGeometry(horizon_geometry.x(), horizon_geometry.y(), 
        #                     horizon_geometry.width(), 0)
        #<<<<<<<<<<<<< Layout and Widget Configuraton >>>>>>>>>>>>>>
        self.full_horizon_height = self.horizon_frame.sizeHint().height() ## full height of the horizon frame 

        self.animation = QPropertyAnimation(self.horizon_frame, b"geometry")
        self.animation.setDuration(400)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)

    
        self.header_frame.setLayout(self.header_layout) ## set header frame layout for notifications and labels
        self.balance_widget.setLayout(self.balance_layout) ## set sky widget for account cards 
        self.balance_widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.balance_layout.setContentsMargins(5, 5, 5, 5)
        self.balance_layout.setSpacing(25)
        self.setObjectName("sky_widget")
        self.setStyleSheet("""
    QFrame#sky_widget {   
        background-color: #0f0f0f;
        border-bottom: 3px solid rgba(255, 215, 0, 0.3); /* golden shimmer */
                                      border-radius: 5px;
        padding: 8px; } """)
        
        
        # from datetime import datetime
        
        # date = datetime.now().strftime("%B %d, %Y  %I:%M")
        # date_label = QLabel(date)
        # date_label.setStyleSheet(""" QLabel {
        #     font-size: 22px;
        #     color: white;
        #     font-weight: bold;
        #     font-family: 'Arial';
        # }""")
        
        # datetime_container = QWidget()
        # datetime_container.setFixedHeight(40)
        # datetime_layout = QHBoxLayout(datetime_container)
        # datetime_layout.addWidget(date_label, alignment=Qt.AlignRight | Qt.AlignTop)
        self.user_entry_container = QWidget()
        self.user_entry_container.setFixedHeight(150)
        self.user_entry_layout = QHBoxLayout()
        self.user_entry_container.setLayout(self.user_entry_layout)
        
        # Add to balance_layout BEFORE horizon_frame
       
        self.balance_layout.addLayout(self.balance_card_layout)
        

        self.balance_layout.addLayout(self.planning_grid)
        self.balance_layout.addWidget(self.user_entry_container, 1)
        # self.balance_layout.addWidget(datetime_container)

        self.balance_layout.addStretch()
        self.header_frame.setStyleSheet("""
            background-color: #4682b4;
            border: 0px;
        """)


        self.horizon_layout = QHBoxLayout()
        
        self.skyline_layout.addWidget(self.header_frame)
        # self.horizon_layout.addWidget(self.balance_widget)
        # self.horizon_frame.setParent(self.balance_widget)
        self.skyline_layout.addWidget(self.balance_widget)
        # self.skyline_layout.addWidget(self.notifcation_panel)
        # self.horizon_frame.setParent(self.notifcation_panel)
        
        self.skyline_layout.addStretch()
        self.setLayout(self.skyline_layout)
        self.data_stream.notification.connect(self.receive_notification)

    def set_goal(self):
        amount = ''
        if self.data_stream.file_manager.file_cabinet.budget_folder['monthly_goal']:
            goal_data = self.data_stream.file_manager.file_cabinet.budget_folder['monthly_goal']
            amount = goal_data['amount']

            card = QFrame()
            # card.mousePressEvent()
            card.setObjectName("GoalCard")
            # card.setFrameStyle(QFrame.StyledPanel | QFrame.Sunken)
            card.setStyleSheet("""
    #GoalCard {
        background-color: #0f0f0f;
                               padding: 2px; margin: 3px;}""")
    #     border-radius: 8px;
    #     border: 5px groove;
    #                         border-color: #444c57; /* golden shimmer */
    #     padding: 12px;
    #     margin: 6px;
    #                         ;
    # }
    # """)
            container = QVBoxLayout()
            card.setLayout(container) ## card to hold label and amount
            card.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
            container.setAlignment(Qt.AlignCenter)
            
            label = QLabel('Goal')
            label.setAlignment(Qt.AlignCenter)
            self.set_label_style(label)
            goal = float(amount)
            value = QLabel(f"${goal:,.2f}")
            value.setAlignment(Qt.AlignCenter)
            
            self.set_amount_style(value)
            container.addWidget(label)
            container.addWidget(value)

            self.planning_grid.addWidget(card, 0, 1)
            container.setAlignment(Qt.AlignCenter)

            # test = mousePressEvent(event = Qt.RightButton)
            # def mousePressEvent(self, event):
            #     if event.button == Qt.RightButton:
            #         return True
            #     super().mousePressEvent(event)
            # if test:
                # self.goal_request.emit(True)
    def set_header_content(self):
        """Sets up the header content with account balances and labels."""
        print("You are not setting hte header content")
        account_balances = self.data_stream.get_account_balances() if self.data_stream else {}
        try:
            if account_balances:
                for i, (name, amount) in enumerate(account_balances.items(), start = 0):
                    card = QFrame()
                    container = QVBoxLayout()
                    card.setObjectName("BalanceCard")
                    card.setStyleSheet("""
            #BalanceCard {
        background-color: #0f0f0f;padding: 1px; margin: 1px;}""")
                                       
                    card.setLayout(container) ## card to hold label and amount
                    card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
                    container.setAlignment(Qt.AlignCenter)
                    
                    label = QLabel(name.replace('_', ' ').title())
                    label.setAlignment(Qt.AlignCenter)
                    self.set_label_style(label)
                    value = QLabel(f"${amount:,.2f}")
                    value.setAlignment(Qt.AlignCenter)
                    
                    self.set_amount_style(value)
                    container.addWidget(label)
                    container.addWidget(value)

                    self.balance_card_layout.addWidget(card, 0, i)
                    container.setAlignment(Qt.AlignCenter)
            else:
                no_data_label = QLabel("No account data available")
                no_data_label.setAlignment(Qt.AlignCenter)
                self.balance_card_layout.addWidget(no_data_label, 0, 0)
        except Exception as e:
            error_label = QLabel(f"Error loading account data: {str(e)}")
            error_label.setAlignment(Qt.AlignCenter)
            self.balance_card_layout.addWidget(error_label, 0, 0)

        self.header_layout.addStretch()
        self.header_frame.setMinimumHeight(4)
        self.header_frame.setFixedHeight(4)      
        # self.balance_layout.addLayout(self.balance_card_layout)
        # self.horizon_layout.addWidget(self.notification_panel)
        self.balance_layout.addStretch()
        self.set_goal()
        self.balance_layout.addWidget(self.horizon_frame) ## add horizon frame to balance layout


        self.balance_layout.addWidget(self.horizon_frame)


    def set_frame_style(self, frame):
        """Sets the style for a given QFrame."""
        frame.setStyleSheet("""
            QFrame {
                background-color: #0f0f0f;
                border: 1px solid #8B5A2B; /* brown shade */
                border-radius: 6px;


            }
        """)   
    
    
    
    def set_label_style(self, label):
        """Sets the style for a given QLabel."""
        label.setStyleSheet("""
                QLabel {
                    font-size: 24px;
                    font-weight: bold;
                    font-family: 'Public Sans';
                    color: white;

                    }
    
            """)
        
    def set_amount_style(self, amount):
        """Sets the style for a given QLabel amount."""
        amount.setStyleSheet("""
                QLabel {
                    font-size: 24px;
                    font-weight: bold;
                    font-family: Space Mono;
                    color: gold;
       
                    }
    
            """)
    



    def toggle_header(self):
        """
        Toggle the forecast dropdown window to show balances and updates.
        """
        self.animation.stop()
        current_geometry = self.horizon_frame.geometry()
        
        if self.horizon_expanded:
            print("The horiczon frame is expanded.....")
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

    def receive_notification(self, notification):
        print(f"Source:  {self}  method:  receive_notification")
        print(f" message received:  {notification}")
        self.toggle_header()
        print("sending the notification to the panel....")
        
        QTimer.singleShot(10, lambda: self.horizon_frame.set_notificatons(notification))
        QTimer.singleShot(10, lambda: self.toggle_header())
        # self.horizon_frame.set_notificatons(notification)
        # self.toggle_header()