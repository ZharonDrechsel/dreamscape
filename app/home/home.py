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
    
    def __init__(self, system_records, ledger, data_stream, controller):
        super().__init__()
        self.system_records = system_records
        self.file_manager = ledger
        
        font_id = QFontDatabase.addApplicationFont(r"fin_app\core\fonts\Lora-VariableFont_wght.ttf")
        font_families = QFontDatabase.applicationFontFamilies(font_id)
        
        # header = SkyLine(self.data_stream)
        header = SkyLine(data_stream)
        header.set_header_content()
        page_layout = QVBoxLayout() # layout for the entire page
        forecast_button_layout = QHBoxLayout() # layout for the forecast button
        self.analyst_panel = RitualUI()# layout for the interactvive text editor panel
        self.interactive_panel = self.analyst_panel.interactive_editor
        # analyst_panel_widget = QWidget() # container for the analyst panel layout
        # interactive_editor = QTextEdit() # interactive text editor for the analyst panel

        

        
        # interactive_editor.setText("This is a test of the analyst panel for AI implementaton")
        # interactive_editor.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        
        
        #self.analyst_panel.addWidget(interactive_editor)
        #analyst_panel_widget.setLayout(self.analyst_panel)
        forecast_button = QPushButton("forecast")
        forecast_button_layout.addWidget(forecast_button)


        page_layout.addWidget(header)
        page_layout.addWidget(self.analyst_panel)
        page_layout.addLayout(forecast_button_layout)

        
        
        #self.analyst_panel.addStretch()
        # self.analyst_panel.addWidget(interactive_editor, stretch=1)
        # interactive_editor.setMinimumHeight(200)
        # interactive_editor.setFixedHeight(200)

        
        self.setLayout(page_layout)
        

        self.horizon_frame = header.horizon_frame
        # Sets geometry animatio for the forecast panel
        self.animation = QPropertyAnimation(self.horizon_frame, b"geometry")
        self.animation.setDuration(400)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        forecast_button.clicked.connect(self.toggle_header)

        
        self.full_horizon_height = self.horizon_frame.sizeHint().height()
 

    def toggle_header(self):
        """
        Toggle the forecast dropdown window to show balances and updates.
        """
        self.animation.stop()
        current_geometry = self.horizon_frame.geometry()
        
        if self.horizon_expanded:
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


    # def interact(self):
    #     input = self.interactive_panel.text()
    #     print(input)