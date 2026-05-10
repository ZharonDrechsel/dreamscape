
from PySide6.QtWidgets import  QVBoxLayout, QWidget, QPushButton, QLabel, QWidget
from PySide6.QtWidgets import  QHBoxLayout, QFrame
from PySide6.QtCore import Qt
from datetime import datetime



class HorizonWindow(QWidget):
    """
    Horizon panel at the top of the application window that displays notifications, upcoming bills,
    and quick access buttons to budget sections.
    """
    def __init__(self):
        super().__init__()
                
        self.horizon_layout = QVBoxLayout() # layout the dropdown forecast panel
        self.forecast_frame = QFrame() # container for forecast information
        self.balance_frame = QFrame() # frame for holding the balnces layout and all the labels
        self.landscape_layout = QHBoxLayout() # layout for the horizontal arangement of the horizon panel
        self.forecast_layout = QVBoxLayout()  #layout for the forecat frame
        self.balance_layout = QHBoxLayout() # layout for the balance frame
   

        self.current_date = datetime.now()
        #<<<<<<<<<<<<<<<<<<<<<<<< Attributes and Buttons >>>>>>>>>>>>>>>>>>>>>>>>


        ## buttons for quick access to budget sections
        self.button_map = {
            'incomes_button ' : QPushButton("Incomes"),
            'expenses ' :  QPushButton("Expenses"),
            'savings ' :  QPushButton("Savings"),
            'investments ' :  QPushButton("Investments")
        }

        
        
        self.notification_label = QLabel() ## notification label for the horizon panel
        self.notification_label.setWordWrap(True)
        welcome_text = "Welcom to DreamScape, your home for personal budgeting and financing"
        self.notification_label.setAlignment(Qt.AlignLeft)
        self.notification_label.setStyleSheet(""" QLabel {
            font-size: 22px;
            color: white;
                                              font-weight: bold;
                                              font-family: 'Arial';
                                             
        }""")


#<<<<<<<<<<<<<<<<<<<<< Layout Setup >>>>>>>>>>>>>>>>>>>>>>>>



        self.forecast_frame.setLayout(self.forecast_layout) ## set forecast frame layout for nqotifications
        self.balance_frame.setLayout(self.balance_layout) ## set balance frame layout foor buttons
       
        self.landscape_layout.addWidget(self.balance_frame) ## add balance frame to horizon layout
        self.landscape_layout.addWidget(self.forecast_frame) ## add forecast frame to horizon layout
        # self.landscape_layout.addWidget(self.balance_frame) ## add balance frame to horizon layout
        # self.set_date()

        self.horizon_layout.addLayout(self.landscape_layout) ## add landscape layout to horizon layout
        self.setLayout(self.horizon_layout) ## set the horizon layout as the main layout

        ## Set alignments and styles
        self.horizon_layout.setAlignment(Qt.AlignTop)
        self.horizon_layout.setContentsMargins(10, 20, 10, 10) 
        self.balance_layout.setAlignment(Qt.AlignRight| Qt.AlignTop)
        self.set_horizon_style(self.button_map)
        self.forecast_layout.addWidget(self.notification_label)
        self.set_notificatons(welcome_text)
        self.forecast_layout.addStretch()
        self.set_horizon_style(self.button_map)
        
    
    # <<<<<<<<<<<<<<<<<<< Methods for Horizon Panel >>>>>>>>>>>>>>>>>>>>>>>>



    def set_horizon_style(self, buttons):
        """ Sets the style for the horizon panel buttons and labels """       
        for name, item in buttons.items():
            item.setStyleSheet(""" QPushButton { color: white; 
                               background-color: #0f0f0f; 
                               border-width: 2px; 
                               border-color: #7C0D0E; border-style: solid; 
                               font-size: 24px; text-align: 
                               center;
                                padding: 10px; } """)

    
    
    def set_notificatons(self, notification):
        """ Sets the notification into the forecast layout """
        # self.forecast_layout.addStretch()
        print(f"Source:  {self}  method:  set_notification")
        print("received message and setting it")
        print(notification)
        self.notification_label.setText(notification)


    def set_date(self):
        # Notification goes in forecast (dropdown area)

        
        # Date/time goes in landscape (stays put)
        date = self.current_date.strftime("%B %d, %Y  %I:%M")
        date_label = QLabel(date)
        date_label.setStyleSheet(""" QLabel {
            font-size: 22px;
            color: white;
            font-weight: bold;
            font-family: 'Arial';
        }""")
        
        # Create container for date/time
        datetime_container = QWidget()
        datetime_container.setFixedHeight(40)
        datetime_layout = QHBoxLayout(datetime_container)
        datetime_layout.addWidget(date_label, alignment=Qt.AlignRight | Qt.AlignTop)
        date_label.setAlignment(Qt.AlignTop)
        # Add to landscape, not forecast
        self.landscape_layout.addWidget(datetime_container)

    def set_balance_frame(self):
        """ Sets the balance frame with buttons for quick access to budget sections """
        button_layout = QHBoxLayout()
        for name, item in self.button_map.items():
            self.balance_layout.addWidget(item)
