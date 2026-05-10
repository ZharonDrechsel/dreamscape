#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0

import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QPushButton, QLabel
from PySide6.QtWidgets import QStackedWidget, QHBoxLayout, QGridLayout, QStackedLayout, QSizePolicy
from PySide6.QtWidgets import QComboBox
from PySide6.QtCore import Qt, Slot, Signal

class QuickView(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        label = QLabel("Quickview loaded!!")
        layout.addWidget(label)
        self.setLayout(layout)
        self.enter_button = QPushButton("next page")
        #self.enter_button.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)  # Prevents automatic stretching

        #self.enter_button.clicked.connect(self.setCurrentIndex(0))