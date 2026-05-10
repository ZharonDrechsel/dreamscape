#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Office Module - Financial Development Application
Author: Zharon Drechesel
Date: 2023-10-01
Version: 1.0.0

Transaction Form
"""

from PySide6.QtWidgets import  QVBoxLayout, QHBoxLayout, QWidget, QPushButton, QLineEdit, QGridLayout, QLabel, QScrollArea
from PySide6.QtWidgets import  QFrame,  QSizePolicy, QGraphicsOpacityEffect
from PySide6.QtCore import QSettings, Qt, QPropertyAnimation, QEasingCurve, QSize, Signal


class TransactionForm(QWidget):
    intent = 'request'
    role = 'update'
    utterance = Signal(str)
    def __init__(self, parent=None):


        super().__init__(parent)
        self.setWindowTitle("Transaction Form")
        # self.setGeometry(100, 100, 400, 300)

        self.entry_frame = QFrame()
        
        self.layout = QVBoxLayout(self)  # full widget layout for dispaly
        self.pair_layout = QHBoxLayout() # horizonal layout for key value pairs
        self.pair_widget = QWidget()     # home widget for the pair layout
        self.v_layout = QVBoxLayout()    # structural layout for left side options
        self.split_layout = QHBoxLayout()   #  horizonatl layout for form design (options | entries)
        self.entry_layout = QVBoxLayout()   #  right side layout for entry labels fand entry fields
        self.options_grid = QGridLayout()   #  Grid layout for options
        self.entry_grid = QGridLayout()    #   grid layout for entries

        self.options_layout = QVBoxLayout()
        self.options_frame = QFrame()
        
        # self.options_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Expanding)
        

        self.options_frame.setLayout(self.options_layout)
        self.pair_widget.setLayout(self.pair_layout)
        self.entry_frame.setLayout(self.entry_layout)
        # self.entry_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            # Separators
        self.top_separator = QFrame()
        self.h_separator = QFrame()
        self.h_separator.setFrameShape(QFrame.HLine)
        self.h_separator.setLineWidth(2)
        # self.h_separator.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Expanding)
        self.v_separator = QFrame()
        self.v_separator.setFrameShape(QFrame.VLine)
        self.v_separator.setLineWidth(2)

        self.speak = QPushButton('Add')
        self.speak.clicked.connect(self.pass_utterance)

    

        

        self.entries = {'date': QLineEdit(), 'type': QLineEdit(), 
                        'amount': QLineEdit(), 'account': QLineEdit(), 
                        'secondary_account': QLineEdit(), 'description': QLineEdit()}
        self.labels = {'date': QLabel("Date:"), 'type': QLabel("Type:"), 
                       'amount': QLabel("Amount:"), 'account': QLabel("Account:"),
                       'secondary_account': QLabel("Secondary Account:"), 'description': QLabel("Description:")}
        
         
        
        self.build_ui()
    
        self.setStyleSheet('''QWidget {background-color: red;}''')
    def build_ui(self):
        """ Initialize the UI components """
        # Card container
        # self.card_layout = QVBoxLayout()
        

        self.options_layout.setContentsMargins(10, 10, 0, 10)
        self.options_layout.setSpacing(5)
        # self.options_layout.setAlignment(Qt.AlignTop)
        
        # self.options_layout.addWidget(self.h_separator, 1, Qt.AlignCenter)
        self.split_layout.addWidget(self.options_frame,1)
        self.split_layout.addWidget(self.v_separator, 0)
        self.split_layout.addWidget(self.entry_frame, 3)
        self.split_layout.addStretch()


        self.layout.addLayout(self.v_layout)
        self.set_form_title()
        self.layout.addWidget(self.top_separator)
        self.layout.addLayout(self.split_layout)
        self.layout.addWidget(self.speak)
        
        self.set_form_content()



    def set_form_title(self):
        """ Set the content of the transaction form """
        # Title
        self.card_intro = QLabel("New Transaction Entry")
        self.card_intro.setAlignment(Qt.AlignCenter)
        self.card_intro.setStyleSheet("QLabel { color: white; font-size: 22px; font-weight: bold; font-family: 'Georgia'; }")
        self.v_layout.addWidget(self.card_intro)

        # Message
        self.card_message = QLabel("Please fill out the details below to record a new transaction.")
        self.card_message.setAlignment(Qt.AlignCenter)
        self.card_message.setWordWrap(True)
        self.card_message.setStyleSheet("QLabel { color: white; font-size: 18px; font-family: 'Georgia'; }")
        self.v_layout.addWidget(self.card_message)

        # Top separator
        self.top_separator.setFrameShape(QFrame.HLine)
        self.top_separator.setFrameShadow(QFrame.Sunken)
        self.top_separator.setLineWidth(2)
        self.top_separator.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)

    def prepare_data(self):
        """ Prepare the data entry fields """
        for item, key in self.labels.items():
            self.pair_layout.addWidget(key)
            self.pair_layout.addWidget(self.entries[item])
        self.layout.addWidget(self.pair_widget)


    def set_form_content(self):
        self.set_options()
        self.set_entries()



    def set_options(self):
        # Account type grid
        # self.option_layout = QGridLayout()
        # self.card_layout = QVBoxLayout()
        # self.option_frame = QFrame()
        # self.option_frame.setLayout(self.card_layout)
        options = ['New', 'Delete', 'Edit']
        self.panel_buttons = [QPushButton("\u203A") for _ in range(len(options))]

        # self.options_layout.setContentsMargins(10, 10, 0, 10)
        # self.options_layout.setSpacing(5)
        # self.options_layout.setAlignment(Qt.AlignTop)
        # self.options_grid.setSpacing(10)
        # self.options_grid.setContentsMargins(10, 10, 10, 10)

        for i, name in enumerate(options):
            self.label = QLabel(name)
            self.label.setStyleSheet("QLabel { color: white; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid;}")
            self.options_grid.addWidget(self.label, i, 0)
            self.options_grid.addWidget(self.panel_buttons[i], i, 1)
            self.panel_buttons[i].setStyleSheet("QPushButton { background-color: black; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid; }")
            self.options_grid.setRowStretch(i, 1)
            self.options_grid.setColumnStretch(i, 1)
            # self.panel_buttons[i].setFixedSize(30, 30)
        self.options_layout.addLayout(self.options_grid)
        self.options_layout.addStretch()
        self.options_grid.setAlignment(Qt.AlignTop)
        

        # Bottom separator
        # self.card_layout.addWidget(self.h_separator, 1, Qt.AlignCenter)
        # self.split_layout.addWidget(self.option_frame)
        # self.split_layout.addWidget(self.v_separator)
        # self.split_layout.addWidget(self.entry_frame)
    def sizeHint(self):
        return QSize(500, 250)

    def set_entries(self):
        """ Set up the data entry fields """
        for index, (item, key) in enumerate(self.entries.items(), start = 0):
            self.make_account_row(item, index) 
            # print(f"row type:   {type(row)}")
        self.entry_layout.addLayout(self.entry_grid)
            


    def make_account_row(self, key: str, index: int) -> QFrame:
            """Create a row for an account with a name and an entry field"""

            row_frame = QFrame()

           
            row_frame.setStyleSheet(
        " QFrame { background-color: black; border-bottom: 2px dotted #000000; padding: 6px 0; margin-bottom: 4px;}")
            layout = QHBoxLayout(row_frame)
            layout.setContentsMargins(10, 10, 10, 10)
            layout.setSpacing(25)
            
        
            
            name = QLabel(key)
            name.setStyleSheet("QLabel { color: #4682b4; font-size: 20px; font-weight: bold; font-family: 'Georgia'; }")
            self.entry_grid.addWidget(name, index, 0)
            # layout.addWidget(name)
            # layout.addStretch()
            
            entry = self.entries[key]
           
    
            # entry.setPlaceholderText()
            entry.setStyleSheet("QLineEdit { background-color: #0f0f0f; font-size: 18px; font-family: 'Georgia'; }")
            entry.setFixedHeight(30)
            entry.setFixedWidth(100)
            # layout.addWidget(entry)
            self.entry_grid.addWidget(entry, index, 1)
            # layout.setAlignment(Qt.AlignRight)
            # layout.addStretch()
            self.entry_grid.setRowStretch(index, 1)
            self.entry_grid.setColumnStretch(index, 1)

    def pass_utterance(self):
        # print( f"#{self.role}<<{self.entries['date'].text()} {self.entries['type'].text()} {self.entries['amount'].text()} {self.entries['account'].text} {self.entries['secondary_account'].text()} {self.entries['description'].text()}>>")
        var =  f"#{self.role}<<{self.entries['date'].text()} {self.entries['type'].text()} {self.entries['amount'].text()} {self.entries['account'].text()} {self.entries['secondary_account'].text()} {self.entries['description'].text()}>>"
        self.utterance.emit(var)



