#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright (c) 2020-2023, RTE (https://fivver.org)
# See AUTHORS.txt

# This file is the main entry point fo the application
# SignIn.py
from PySide6.QtWidgets import  QVBoxLayout, QWidget, QPushButton, QLabel, QLineEdit
from PySide6.QtWidgets import  QHBoxLayout, QFormLayout, QFrame, QSizePolicy
from PySide6.QtWidgets import QLabel
from PySide6.QtCore import QTimer, Qt

from PySide6.QtCore import Signal
from PySide6.QtGui import QFont
from .ritualUI import RitualUI # type: ignore


class SignIn(QWidget):
    """
    The Log In module handles sign in procedures and logic. This module is seperated from the main 
    app for funcinoality purposes
    """

    login_valid  = Signal(bool)
    files = Signal(object)

    def __init__(self, system_records):
        super().__init__()
        
        layout = QVBoxLayout()
        self.analyst_layout = QVBoxLayout()
        self.info_frame = QFrame()
        self.analyst_panel = RitualUI()
        label = QLabel("Sign-In Page Loaded!")
        
        layout.addWidget(label)
        self.analyst_layout.addWidget(self.analyst_panel)
 
        self.text_editor = self.analyst_panel.interactive_editor


        # Create header frame and layout
        header_frame = QWidget()
        header_layout = QHBoxLayout()
        header_frame.setLayout(header_layout)
        #header_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        # Add label to header frame
        header = QLabel("Account Access")
        header.setStyleSheet("""
            QLabel {             
                            font-size: 32px;
                            font-weight : bold;
                            font-family : 'Lato';
                            color : #000000;}""")
        header_layout.addWidget(header)

        # Style the header frame
        header_frame.setStyleSheet("""
            background-color: #4682b4;
            border: 0px;
        """)

    
        # layout.addWidget(header_frame)
        vertical_center = QVBoxLayout()
        #
        vertical_center.addStretch()
    
        #header_layout.addStretch()
        header_frame.setFixedHeight(100)
        
        user_label = QLabel("Username")
        user_font = QFont('Arial', 18)
        user_label.setFont(user_font)
        user_label.setStyleSheet("""
        user_label {
        background-color: #0f0f0f;
        color: white;
        font-size: 18px;
        padding: 6px;
        font-family: 'Public Sans;
    }""")

        self.user_entry = QLineEdit()
        self.user_entry.returnPressed.connect(self.validate_user)
        self.user_entry.setFixedWidth(200)  # locks width to 200px
        self.user_entry.setFixedHeight(30)

        self.user_entry.setStyleSheet("""
            QLineEdit {
                font-size: 28px;
                font-family: 'Public Sans';
                color: white;
                background-color: #0f0f0f;
                border: none;
            }
        """)


        pass_label = QLabel('Password')
        pass_font = QFont('Arial', 18)
        pass_label.setFont(pass_font)

        self.pass_entry = QLineEdit()
        self.pass_entry.setFixedHeight(30)
        self.pass_entry.setFixedWidth(200)

        submit = QPushButton("Sign In")
        submit.setFixedHeight(20)
        submit.setFixedWidth(100)
        submit.setStyleSheet("""
    QPushButton {
        background-color: #AA336A;
        color: white;
        font-size: 16px;
        font-family: 'Georgia';
        border: none;
        padding: 6px 12px;
    }
    QPushButton:hover {
        background-color: #CC4477;
    }
""")
        submit.clicked.connect(self.validate_user)
        center_widget = QWidget()
        log_in_layout = QFormLayout()
        row_layout = QHBoxLayout()
        #self.info_frame.setLayout(log_in_layout)
        log_in_layout.addRow(user_label, self.user_entry)
        log_in_layout.addRow(pass_label, self.pass_entry)
        log_in_layout.addRow(submit)
        center_widget.setLayout(log_in_layout)
        row_layout.addStretch()
        row_layout.addWidget(center_widget)
        row_layout.addStretch()

        

        vertical_center.addLayout(row_layout)
        layout.setSpacing(20)
        log_in_layout.setContentsMargins(0, 30, 30, 30)
        
        
        layout.addWidget(header_frame)
        layout.addStretch()
        layout.addLayout(vertical_center)
        layout.addStretch()
        layout.addLayout(self.analyst_layout)
 
        self.setLayout(layout)
        #layout.addStretch()
        log_in_layout.setAlignment(Qt.AlignCenter | Qt.AlignCenter)  # Align right
        log_in_layout.setFormAlignment(Qt.AlignHCenter)


        self.intro_label = ("Welcom to the Hoirzon Financial Home by Dreamscape, introducing Ritual AI, your personal financial assistant. How can I help you today?"
        ""
        "This is a beta version 1.01. The AI compenent is not yet fully initialized. Instead,"
        "it will be recognized through a REGEX conditional function that takes apart sentence strcutrues in order to determine the base class of th sentence.Thes classes include:"
        "Exlamitive"
        "Interoaggative"
        "Imerative"
        "Declaritive"
        ""
        "Also, request is recognizd as an intent")
        # self.intro_label = QLabel("")  # Label to display the text
        #self.text_editor.setWordWrapMode(True)  # Enable word wrapping

        self.current_index = 0
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_text)

        self.start_typing()


    def start_typing(self):
        """Start the typewriter effect."""
        self.current_index = 0
        self.text_editor.setText("")  # Clear the label
        self.timer.start(30)  # Set the interval (50ms per character)


    def update_text(self):
        """Update the label with the next character."""
        if self.current_index < len(self.intro_label):
            self.text_editor.setText(self.intro_label[:self.current_index])

            #self.text_editor.setText(self.intro_label + self.intro_label[self.current_index])
            self.current_index += 1
        else:
            self.timer.stop()  # Stop the timer when the text is fully displayed

        self.text_editor.setStyleSheet("""
        QTextEdit {
            background-color: #0f0f0f;
            color: #e0e0e0;
            font-family: 'Lora';
            font-size: 24px;
            border: none;
            padding: 10px;
        }
    """)


    def validate_user(self):
        input = self.analyst_panel.submit_entry()
        user = self.user_entry.text()
        password = self.pass_entry.text()
        username = ['Zharon']
        password = ['ellie']
       
        if user in username:
            self.login_valid.emit(True)
        else:
            self.login_valid.emit(False)





