from PySide6.QtWidgets import  QVBoxLayout, QWidget, QPushButton, QLabel, QLineEdit
from PySide6.QtWidgets import  QHBoxLayout, QFormLayout

from PySide6.QtCore import Signal
from PySide6.QtGui import QFont



class FileManager(QWidget):
    def __init__(self):
        super().__init__()  # This is the key line!
        layout = QVBoxLayout()
        label = QLabel("Welcome to the Files page!")
        layout.addWidget(label)
        self.setLayout(layout)
