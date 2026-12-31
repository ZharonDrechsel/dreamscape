class MyDash(QWidget):
    
    horizon_expanded = True # Track the state of the horizon panel for animation
    
    def __init__(self):
        super().__init__()

        font_id = QFontDatabase.addApplicationFont(r"fin_app\core\fonts\Lora-VariableFont_wght.ttf")
        font_families = QFontDatabase.applicationFontFamilies(font_id)
        

        page_layout = QVBoxLayout() # layout for the entire page
        self.horizon_frame = HorizonWindow() # Class import from horizon.py, dropdown forecast panel
        header_frame = QWidget() # container for the header layout, account labels   
        header_layout = QHBoxLayout() # layout for the header frame
        forecast_button_layout = QHBoxLayout() # layout for the forecast button
        self.analyst_panel = QHBoxLayout() # layout for the interactvive text editor panel
        analyst_panel_widget = QWidget() # container for the analyst panel layout
        self.sky_widget = QFrame() #  container for the balance layout to display amounts
        self.sky_layout = QHBoxLayout() # layout for the sky widget to hold the balance layout  
        account_labels_layout = QGridLayout() # layout for the account labels in the header frame
        self.balance_layout = QGridLayout() # layout for the balance frame
        interactive_editor = QTextEdit() # interactive text editor for the analyst panel

        
        header_frame.setLayout(header_layout)
        self.sky_widget.setLayout(self.sky_layout)
        #self.sky_widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        
        self.sky_widget.setStyleSheet("""
    
    
                                      

    QFrame#sky_widget {   
        background-color: #0f0f0f;
        border: 1px;
        border-bottom: 1px solid rgba(255, 215, 0, 0.3); /* golden shimmer */
        padding: 8px; } """)
        self.sky_widget.setObjectName("sky_widget")

        
        header_frame.setStyleSheet("""
            background-color: #4682b4;
            border: 0px;
        """)


#         self.horizon_frame.setStyleSheet("""
#     QFrame#horizon_frame {
#         background-color: transparent;
#         padding: 8px;
#         border-bottom: 1px solid rgba(255, 215, 0, 0.3); /* golden shimmer */
#     }
# """)

        # current placeholder for accont balances, will be obsolete once the db is created
        self.amount__map = {
            "goal_amount" : QLabel("100.00"),
            "savings_amount" :  QLabel('50.00'),
            "current_savings" : QLabel("50.00"),
            "checking_amount" : QLabel("1000.09")      

        }
        
        # current placeholder for accont labels, will be obsolete once the db is created
        self.account_map = {
            "goal_label" : QLabel('Goal'),
            "saving_label" :  QLabel('Savings'),
            "current_savings_label" :  QLabel("This month"),
            "checking_label" : QLabel("Checking"),   

        }


       
        for name, label in self.account_map.items():
            label.setStyleSheet("""
                QLabel {
                    font-size: 24px;
                    font-weight: bold;
                    font-family: 'Arial';
                    color: black;
                                padding-right : 100;
                                padding-left : 50
                    }
    
            """)

        
        for name, value in self.amount__map.items():

            value.setStyleSheet("""
                QLabel {
                    font-size: 24px;
                    font-weight: bold;
                    font-family: Arial;
                    color: gold;
                           
                                padding-right : 100;
                                padding-left : 50
                    }
    
            """)

        
        ## Layout population
        ## Adds the account labels to the header frame
        for i, (key, widget) in enumerate(self.account_map.items(), start = 0):
            account_labels_layout.addWidget(widget, 0, i)
            
            #account_labels_layout.columnStretch(i)
            widget.setFixedWidth(250)
            # self.balance_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            


        header_layout.addLayout(account_labels_layout)
        header_layout.addStretch()
        page_layout.addWidget(header_frame)
        header_frame.setMinimumHeight(100)
        header_frame.setFixedHeight(100)
        
        ## Adds the account amounts to the sky widget
        for i, (key, widget) in enumerate(self.amount__map.items(), start = 0):
            self.balance_layout.addWidget(widget, 0, i)
        
            #self.balance_layout.columnStretch(i)
            widget.setFixedWidth(250)
            # self.balance_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.sky_layout.addLayout(self.balance_layout)
        page_layout.addWidget(self.sky_widget)
        self.sky_layout.addStretch()
            
            
        
        
        interactive_editor.setText("This is a test of the analyst panel for AI implementaton")
        interactive_editor.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        self.analyst_panel.addWidget(interactive_editor)
        analyst_panel_widget.setLayout(self.analyst_panel)
        forecast_button = QPushButton("forecast")
        forecast_button_layout.addWidget(forecast_button)


        page_layout.addWidget(self.horizon_frame)
        page_layout.addWidget(analyst_panel_widget)
        page_layout.addLayout(forecast_button_layout)

        self.analyst_panel.addStretch()
        self.analyst_panel.addWidget(interactive_editor, stretch=1)
        interactive_editor.setMinimumHeight(200)
        interactive_editor.setFixedHeight(200)

        
        self.setLayout(page_layout)
        
        header_frame.setFixedHeight(100)

        
        # Sets geometry animatio for the forecast panel
        self.animation = QPropertyAnimation(self.horizon_frame, b"geometry")
        self.animation.setDuration(400)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        forecast_button.clicked.connect(self.toggle_header)

        
        self.full_horizon_height = self.horizon_frame.sizeHint().height()
        print(self.full_horizon_height)


        print(self.sky_widget.sizePolicy().horizontalPolicy())
        print(header_frame.sizePolicy().horizontalPolicy())