#!/usr/bin/selfenv python3
# -*- coding: utf-8 -*-

# interactive ritual ai inteface
## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0

from PySide6.QtWidgets import QWidget, QHBoxLayout, QTextEdit
from PySide6.QtWidgets import QSizePolicy, QPushButton
from PySide6.QtCore import QObject


class RitualUI(QWidget):
    """
    RitualUI represents an interactive INFO panel with display output and text editor input.
    It is designed to be integrated into the main application window as a modular componsfnent.
    """
    def __init__(self):
        """Initializes the RitualUI widget, sets up layouts, and configures the text editor.
         Parameters
         ----------
         None
         
         Attributes
         ----------
         ritual_interface : QWidget
             Container for the ritual panel layout.
         ritual_layout : QHBoxLayout
             Layout for the interactive text editor panel.
         interactive_editor : QTextEdit
             Interactive text editor for user input.
         """
        
        super().__init__()

        self.ritual_interface = QWidget() # container for the analyst panel layout
        self.ritual_layout = QHBoxLayout() # layout for the interactvive text editor panel
        self.interactive_editor = QTextEdit() # interactive text editor for the analyst panel
        submit = QPushButton('enter')


     
        self.interactive_editor.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)


        
        self.ritual_layout.addWidget(self.interactive_editor, stretch=1)
        self.interactive_editor.setMinimumHeight(75)
        self.interactive_editor.setFixedHeight(75)
        self.setLayout(self.ritual_layout)

        submit.clicked.connect(self.submit_entry)

    def submit_entry(self):
        input = self.interactive_editor.toPlainText()
        return input