#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0


import sys
from PySide6.QtWidgets import  QVBoxLayout, QWidget, QPushButton, QLabel, QLineEdit
from PySide6.QtWidgets import  QHBoxLayout, QFormLayout

from PySide6.QtCore import Signal
from PySide6.QtGui import QFont
import seaborn
import locale
import datetime        
#from header_widget import HeaderWidget # type: ignore


class Transactions(QWidget):
    def __init__(self):
        super().__init__()
        page_layout = QVBoxLayout()
        header_frame = QWidget()
        header_layout = QHBoxLayout()
        header_frame.setLayout(header_layout)
        header = QLabel("This is the transactions page")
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

            
        page_layout.addWidget(header_frame)
        label = QLabel("Sign-In Page Loaded!")
        page_layout.addWidget(label)
        self.setLayout(page_layout)
        header_layout.addStretch()
        header_frame.setFixedHeight(100)


    # def __init__(self):
    #     super().__init__()
    #     page_layout = QVBoxLayout()
    #     page_layout.addWidget(HeaderWidget("This is the transactions page"))

    #     label = QLabel("Sign-In Page Loaded!")
    #     page_layout.addWidget(label)

    #     self.setLayout(page_layout)
