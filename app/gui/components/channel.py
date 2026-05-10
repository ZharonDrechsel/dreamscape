#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0

from PySide6.QtWidgets import  QVBoxLayout, QWidget, QLabel, QGridLayout, QFrame, QStackedLayout, QScrollArea
from PySide6.QtWidgets import  QHBoxLayout, QTextEdit, QGraphicsOpacityEffect
from PySide6.QtCore import Qt, QRect, QEasingCurve
from PySide6.QtCore import  QPropertyAnimation,Signal
from PySide6.QtGui import QFontDatabase, Qt
from PySide6.QtWidgets import  QSizePolicy


class Channel(QScrollArea):
    def __init__(self, data = None):
        super().__init__()
        self.setObjectName('activity')
        self.channel_widget = QWidget()
        self.main_layout = QVBoxLayout()
        self.main_layout.setAlignment(Qt.AlignTop)

        
        self.setWidgetResizable(True)  # Important: allows resizing with window
        self.channel_widget.setLayout(self.main_layout)
        self.setWidget(self.channel_widget)
        self.setFrameShape(QFrame.NoFrame)
        # self.viewport().setStyleSheet("{ border: none; background-color: #0f0f0f; }")
        self.viewport().setStyleSheet(" {border: none; background-color: transparent;} ")
        self.channel_widget.setStyleSheet("QWidget{bacground-color: #0f0f0f;}")

    def clear_scroll_area(self):
        while self.count():
            item = self.takeAt(0)
            widget = item.widget()
            if widget:
                widget.setParent(None)
                widget.deleteLater()


    def animate_panel_in(self): 
        from PySide6.QtWidgets import QApplication
        # Force layout to complete BEFORE animating
        self.updateGeometry()
        self.activate()
        QApplication.processEvents()  # Critical: let Qt finish layout
        
        # Now animate
        self.opacity = QGraphicsOpacityEffect()
        self.scroll_widget.setGraphicsEffect(self.opacity)
        self.opacity.setOpacity(0.0)
        self.fade = QPropertyAnimation(self.opacity, b"opacity")
        self.fade.setDuration(300)
        self.fade.setStartValue(0.0)
        self.fade.setEndValue(1.0)
        self.fade.start()