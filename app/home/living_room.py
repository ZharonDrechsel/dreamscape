#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0


import sys
import os
from PySide6.QtWidgets import  QVBoxLayout, QWidget, QPushButton
from PySide6.QtWidgets import  QHBoxLayout, QTextEdit
from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import  QSizePolicy
from PySide6.QtCore import  QRect, QEasingCurve
from PySide6.QtCore import QPropertyAnimation


import locale


# from .skyline import SkyLine # type: ignore
from ..ritualUI import RitualUI 
from ..skyline import SkyLine # type: ignore




locale.setlocale(locale.LC_ALL, '')



class LivingRoom(QWidget):
    
    horizon_expanded = True # Track the state of the horizon panel for animation
    
    def __init__(self, system_records, data_stream, controller, comm):
        super().__init__()
        self.system_records = system_records
  
        
        font_id = QFontDatabase.addApplicationFont(r"fin_app\core\fonts\Lora-VariableFont_wght.ttf")
        font_families = QFontDatabase.applicationFontFamilies(font_id)
        
 
        skyline = SkyLine(data_stream)
        skyline.set_header_content()


        page_layout = QVBoxLayout() # layout for the entire page
        forecast_button_layout = QHBoxLayout() # layout for the forecast button
        self.analyst_panel = RitualUI()# layout for the interactvive text editor panel
        self.interactive_panel = self.analyst_panel.interactive_editor

        forecast_button = QPushButton("forecast")
        forecast_button_layout.addWidget(forecast_button)


        page_layout.addWidget(skyline)
        
        page_layout.addWidget(self.analyst_panel)
        page_layout.addLayout(forecast_button_layout)

        page_layout.addWidget(comm)
        
        self.setLayout(page_layout)
        forecast_button.clicked.connect(skyline.toggle_header)

  

