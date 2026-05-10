#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright (c) 2020-2023, RTE (https://fivver.org)
# See AUTHORS.txt

# This file is the main entry point fo the application
# SignIn.py
import sys
from PySide6.QtWidgets import  QVBoxLayout, QWidget, QPushButton, QLabel, QLineEdit
from PySide6.QtWidgets import  QHBoxLayout, QFormLayout

from PySide6.QtCore import Signal
from PySide6.QtGui import QFont




class SignIn(QWidget):
    validation  = Signal(bool)
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()
        label = QLabel("Sign-In Page Loaded!")
        layout.addWidget(label)
        # self.validation.connect(self.validate_user)
        #self.setStyleSheet("""background-color: #000000""")
        #self.setStyleSheet(f"background-color: {Theme.BACKGROUND}; color: {Theme.TEXT};")
       

        # Create header frame and layout
        header_frame = QWidget()
        header_layout = QHBoxLayout()
        header_frame.setLayout(header_layout)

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

    
        layout.addWidget(header_frame)
       
        self.setLayout(layout)
        header_layout.addStretch()
        header_frame.setFixedHeight(100)
        
        user_label = QLabel("Username")
        user_font = QFont('Arial', 18)
        user_label.setFont(user_font)
        
        
        self.user_entry = QLineEdit()
        self.user_entry.setFixedWidth(200)  # locks width to 200px
        self.user_entry.setFixedHeight(30)
        

        pass_label = QLabel('Password')
        pass_font = QFont('Arial', 18)
        pass_label.setFont(pass_font)

        self.pass_entry = QLineEdit()
        self.pass_entry.setFixedHeight(30)
        self.pass_entry.setFixedWidth(200)

        submit = QPushButton("Sign In")
        submit.setFixedHeight(20)
        submit.setFixedWidth(100)
        submit.clicked.connect(self.validate_user)

        log_in_layout = QFormLayout()
        log_in_layout.addRow(user_label, self.user_entry)
        log_in_layout.addRow(pass_label, self.pass_entry)
        log_in_layout.addRow(submit)
        layout.addLayout(log_in_layout)
        layout.setSpacing(20)
        log_in_layout.setContentsMargins(30, 30, 30, 30)
        layout.addStretch()


    def validate_user(self):
        user = self.user_entry.text()
        password = self.pass_entry.text()
        username = ['Zharon']
        password = ['ellie']
        if user not in username:
            self.validation.emit(False)
        else:
           #self.controller.show_frame("FileManager")  # opens the file manager page
            self.validation.emit(True)
  

    def validate_login(self, valid = False):
        if valid:
            self.setCurrentIndex(0)
        