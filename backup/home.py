#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0


import sys
import os
from PySide6.QtWidgets import  QVBoxLayout, QWidget, QPushButton, QLabel, QLineEdit
from PySide6.QtWidgets import  QHBoxLayout, QFormLayout, QGridLayout, QFrame
from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import QSpacerItem, QSizePolicy
from PySide6.QtCore import Qt, QRect, QEasingCurve
from PySide6.QtCore import Signal, QPropertyAnimation
from PySide6.QtWidgets import QGraphicsOpacityEffect

from PySide6.QtGui import QFont
import seaborn
import locale
import datetime
from header_widget import HeaderWidget # type: ignore
from horizon import HorizonWindow # type: ignore

locale.setlocale(locale.LC_ALL, '')

# class MyDash(QWidget):
#     def __init__(self):
#         super().__init__()

#         font_id = QFontDatabase.addApplicationFont("Lora-VariableFont_wght.ttf")
#         font_families = QFontDatabase.applicationFontFamilies(font_id)
        
#         self.horizon_expanded = True
#         #self.horizon_frame.setMaximumHeight(0) ## for a collapsed state


#         page_layout = QVBoxLayout()
#         header_frame = QWidget()
#         header_layout = QHBoxLayout()
#         #header_layout.setSpacing(200)
#        # header_layout.setContentsMargins(10, 25, 10, 0)  # left, top, right, bottom

#         header_frame.setLayout(header_layout)


#         #spacer = QSpacerItem(100, 20, QSizePolicy.Fixed, QSizePolicy.Minimum)
#         # header_layout.addItem(spacer)

#         header = QLabel("Horizon")
#         header.setStyleSheet(f"""
#             QLabel {{
#                 font-size: 32px;
#                 font-weight: bold;
#                 font-family: '{font_families[4]}';
#                 color: #c2bdb6;
#                 padding-right: 100
#             }}
#         """)

#         header_layout.addWidget(header)
#         # goal = QLabel("Goal")
#         # goal.setStyleSheet(f"""
#         #     QLabel {{
#         #         font-size: 26px;
#         #         font-weight: bold;
#         #         font-family: '{font_families[4]}';
#         #         color: gold;
                
#         #     }}
#         # """)
#         # header_layout.addWidget(goal)

#         # Style the header frame
#         header_frame.setStyleSheet("""
#             background-color: #4682b4;
#             border: 0px;
#         """)

            
#         page_layout.addWidget(header_frame)
#         header_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
#         header_frame.setMinimumHeight(100)
#         header_frame.setFixedHeight(100)
        
#         self.horizon_frame = QFrame() # container for all the layouts and drop down animation
#         horizon_layout = QVBoxLayout() # layout the dropdown forecast panel
#         forecast_frame = QFrame() # container for forecast information
#         self.balance_frame = QFrame() # frame for holding the balnces layout and all the labels
#         landscape_layout = QHBoxLayout() # layout for the horizontal arangement of the horizon panel
#         forecast_layout = QVBoxLayout()  #layout for the forecat frame
#         balance_layout = QHBoxLayout() # layout for the balance frame
       

        

        
        
        
#         # account_labels = [goal_label, saving_label, current_savings_label, checking_label]
#         # balance_labels = [goal_amount, savings_amount, current_savings, checking_amount]

            
#         self.amount__map = {
#             "goal_amount" : QLabel("100.00"),
#             "savings_amount" :  QLabel('50.00'),
#             "current_savings" : QLabel("50.00"),
#             "checking_amount" : QLabel("1000.09")      

#         }

#         self.account_map = {
#             "goal_label" : QLabel('Goal:'),
#             "saving_label" :  QLabel('Savings:'),
#             "current_savings_label" :  QLabel("This month:"),
#             "checking_label" : QLabel("Checking:"),   

#         }

        
#         self.set_horizon_style(self.amount__map, self.account_map)
        


#         forecast_button = QPushButton("forecast")
#         forecast_button_layout = QHBoxLayout()
#         forecast_button_layout.addWidget(forecast_button)
        

    

   
        
#         forecast_layout.addWidget(forecast_frame)
#         balance_layout.addWidget(self.balance_frame)
       
#         #landscape_layout.addLayout(forecast_button_layout)
 
#         landscape_layout.addLayout(forecast_layout)
#         landscape_layout.addLayout(balance_layout)

#         # set a horizontal laout for the contents of the horizon
#         horizon_layout.addLayout(landscape_layout)

#         self.horizon_frame.setLayout(horizon_layout)
#         page_layout.addWidget(self.horizon_frame)
#         page_layout.addLayout(forecast_button_layout)
        
#         #self.full_horizon_height = self.horizon_frame.sizeHint().height()
        
       
        
#         #forecast_button_layout.setAlignment(Qt.AlignLeft | Qt.AlignTop)
 
    


        
        


        

    
#         account_list = []
#         amount_list = []
#         for name, account in self.account_map.items():
#             account_list.append(account)
#         for name, amount in self.amount__map.items():
#             amount_list.append(amount)

#         pair_list = list(zip(account_list, amount_list))
#         for index, pair in enumerate(pair_list, start = 0):
#             pair_widget = QWidget()
#             pair_layout = QHBoxLayout()
#             account_widget = pair[0]
#             amount_widget = pair[1]
#             pair_layout.addWidget(account_widget)
#             pair_layout.addWidget(amount_widget)
#             pair_widget.setLayout(pair_layout)

#             balance_layout.addWidget(pair_widget)


        
    

#         #self.set_horizon_style(horizon_text, horizon_values)

#         #self.horizon_frame.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
#         horizon_layout.setContentsMargins(10, 20, 10, 10)  # left, top, right, bottom
#         balance_layout.setAlignment(Qt.AlignRight| Qt.AlignTop)




#         # page_layout.addLayout(horizon_layout)



    
#         self.setLayout(page_layout)
#         header_layout.addStretch()
#         header_frame.setFixedHeight(100)
#         forecast_button.clicked.connect(self.toggle_header)

#         self.animation = QPropertyAnimation(self.horizon_frame, b"geometry")
#         self.animation.setDuration(400)
#         self.animation.setEasingCurve(QEasingCurve.OutCubic)
#         forecast_button.clicked.connect(self.toggle_header)
            
    
#         self.full_horizon_height = self.balance_frame.sizeHint().height()

#         # geom = horizon_frame.geometry()
#         # x = geom.x()
#         # y = geom.y()
#         # width = geom.width()
#         # height = geom.height()


#     # def set_horizon(self):
#     #     full_height = self.full_horizon_height
#     #     #balance_height = self.full_balance_height
        

#     #     animation = QPropertyAnimation(self.horizon_frame, b"maximumHeight")
#     #     animation.setDuration(400)
#     #     animation.setEasingCurve(QEasingCurve.OutCubic)

#     #     if self.horizon_expanded:
#     #         animation.setStartValue(full_height)
#     #         animation.setEndValue(0)
#     #         self.horizon_expanded = False
#     #         #self.horizon_frame.setMaximumHeight(0)
  

#     #     else:
#     #         animation.setStartValue(0)
#     #         animation.setEndValue(full_height)

#     #         self.horizon_expanded = True
     
       
#     # def set_horizon(self):
#     #     full_height = self.full_horizon_height

#     #     animation = QPropertyAnimation(self.horizon_frame, b"maximumHeight")
#     #     #animation.setEasingCurve(QEasingCurve.OutBounce)
#     #     animation.setDuration(400)
        

#     #     if self.horizon_expanded:
#     #         animation.setStartValue(self.horizon_frame.height())
#     #         animation.setEndValue(0)

#     #         def hide_after():
#     #             self.horizon_frame.hide()

#     #         animation.finished.connect(hide_after)
#     #         self.horizon_expanded = False
#     #     else:
#     #         self.horizon_frame.show()
#     #         animation.setStartValue(0)
#     #         animation.setEndValue(full_height)
#     #         self.horizon_expanded = True

#     #     animation.start()

       


# #         animation.start()
# #         #self.horizon_expanded = not self.horizon_expanded
# #         print(self.horizon_expanded)
# # \

#     # def fade_in_horizon(self):
#     #     effect = QGraphicsOpacityEffect()
#     #     self.horizon_frame.setGraphicsEffect(effect)

#     #     animation = QPropertyAnimation(effect, b"opacity")
#     #     animation.setDuration(400)
#     #     animation.setStartValue(0)
#     #     animation.setEndValue(1)
#     #     animation.setEasingCurve(QEasingCurve.OutCubic)

#     #     self.horizon_frame.show()
#     #     animation.start()



#     # def toggle_horizon(self):
#     #     # Set up opacity effect if it's not already applied
#     #     if not self.horizon_frame.graphicsEffect():
#     #         effect = QGraphicsOpacityEffect()
#     #         self.horizon_frame.setGraphicsEffect(effect)
#     #     else:
#     #         effect = self.horizon_frame.graphicsEffect()

#     #     animation = QPropertyAnimation(effect, b"opacity")
#     #     animation.setDuration(400)
#     #     animation.setEasingCurve(QEasingCurve.OutCubic)

#     #     if self.horizon_frame.isVisible():
#     #         # Fade out
#     #         animation.setStartValue(1)
#     #         animation.setEndValue(0)

#     #         def hide_after():
#     #             self.horizon_frame.hide()

#     #         animation.finished.connect(hide_after)
#     #     else:
#     #         # Prepare for fade-in
#     #         self.horizon_frame.show()
#     #         animation.setStartValue(0)
#     #         animation.setEndValue(1)

#     #     animation.start()



#     # def fade_labels(label_list, fade_in=True):
#         # effect = QGraphicsOpacityEffect()

#         # label.setGraphicsEffect(effect)

#         # animation = QPropertyAnimation(effect, b"opacity")
#         # animation.setDuration(500)
#         # animation.setStartValue(0 if fade_in else 1)
#         # animation.setEndValue(1 if fade_in else 0)
#         # animation.setEasingCurve(QEasingCurve.OutCubic)
#         # animation.start()

#     # def fade_labels(self, label_list, fade_in=True):
#     #     for label in label_list:
#     #         effect = QGraphicsOpacityEffect()
#     #         label.setGraphicsEffect(effect)

#     #         animation = QPropertyAnimation(effect, b"opacity")
#     #         animation.setDuration(400)
#     #         animation.setEasingCurve(QEasingCurve.OutCubic)

#     #         if fade_in:
#     #             animation.setStartValue(0)
#     #             animation.setEndValue(1)
#     #         else:
#     #             animation.setStartValue(1)
#     #             animation.setEndValue(0)

#     #         animation.start()



#     def toggle_header(self):
#         self.animation.stop()
#         current_geometry = self.horizon_frame.geometry()
        
#         if self.horizon_expanded:
#             start_geometry = current_geometry
#             end_geometry = QRect(current_geometry.x(), current_geometry.y(), 
#                             current_geometry.width(), 0)
#         else:
#             start_geometry = current_geometry
#             end_geometry = QRect(current_geometry.x(), current_geometry.y(), 
#                             current_geometry.width(), self.full_horizon_height)
        
#         self.animation.setStartValue(start_geometry)
#         self.animation.setEndValue(end_geometry)
#         self.animation.start()
#         self.horizon_expanded = not self.horizon_expanded



   
#     # def toggle_frame(self):
#     #     label_widgets = []
#     #     value_widgets = []

#     #     for name, widget in self.account_map.items():
#     #         label_widgets.append(widget)
#     #     for name, widget in self.amount__map.items():
#     #         value_widgets.append(widget)

#         # if self.horizon_expanded:
#         #     # Fade out labels
#         #     account_labels = [label for label in label_widgets]
#         #     value_labels = [value for value in value_widgets]
#         #     for label in account_labels:
#         #         self.fade_label(label, fade_in=False)
#         #     for label in value_labels:
#         #         self.fade_label(label, fade_in=False)
#         #     self.horizon_frame.hide()
#         #     self.horizon_expanded = False
#         # else:
#         #     self.horizon_frame.show()
#         #     account_labels = [label for label in label_widgets]
#         #     value_labels = [value for value in value_widgets]
#         #     for label in account_labels:
#         #         self.fade_label(label, fade_in=False)
#         #     for label in value_labels:
#         #         self.fade_label(label, fade_in=False)
#         #     self.horizon_expanded = True


#         # all_labels = label_widgets + value_widgets

#         # if self.horizon_expanded:
#         #     self.fade_labels(all_labels, fade_in=False)
#         #     # self.horizon_frame.hide()
#         #     self.horizon_expanded = False
#         # else:
#         #     # self.horizon_frame.show()
#         #     self.fade_labels(all_labels, fade_in=True)
#         #     self.horizon_expanded = True


#         # self.system_records = system_records
#         # self.file_set = self.system_records.file_set
#         # self.file_manager = self.system_records.file_cabinet

#     # def __init__(self):
#     #     super().__init__()
#     #     page_layout = QVBoxLayout()
#     #     page_layout.addWidget(HeaderWidget("This is the Dashboard"))

#     #     label = QLabel("Dashboard!")
#     #     page_layout.addWidget(label)

#     #     self.setLayout(page_layout)

        
#     def set_horizon_style(self, labels, values):
        
#         for name, label in labels.items():
#             label.setStyleSheet("""
#                 QLabel {
#                     font-size: 24px;
#                     font-weight: bold;
#                     font-family: 'Arial';
#                     color: white;
#                     }
    
#             """)

#         for name, value in values.items():

#             value.setStyleSheet("""
#                 QLabel {
#                     font-size: 24px;
#                     font-weight: bold;
#                     font-family: Arial;
#                     color: gold;
#                     }
    
#             """)





class MyDash(QWidget):
    horizon_expanded = True
    
    def __init__(self):
        super().__init__()

        font_id = QFontDatabase.addApplicationFont("Lora-VariableFont_wght.ttf")
        font_families = QFontDatabase.applicationFontFamilies(font_id)
        

        page_layout = QVBoxLayout()
        self.horizon_frame = HorizonWindow()
        header_frame = QWidget()
        header_layout = QHBoxLayout()
        forecast_button_layout = QHBoxLayout()
        
        
        header_frame.setLayout(header_layout)

        
        header = QLabel("Horizon")
        header.setStyleSheet(f"""
            QLabel {{
                font-size: 32px;
                font-weight: bold;
                font-family: '{font_families[4]}';
                color: #c2bdb6;
                padding-right: 100
            }}
        """)

        header_layout.addWidget(header)
        header_frame.setStyleSheet("""
            background-color: #4682b4;
            border: 0px;
        """)

            
        page_layout.addWidget(header_frame)
        header_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        header_frame.setMinimumHeight(100)
        header_frame.setFixedHeight(100)
        
        
        
        
  
        forecast_button = QPushButton("forecast")
        forecast_button_layout.addWidget(forecast_button)
        
        page_layout.addWidget(self.horizon_frame)
        page_layout.addLayout(forecast_button_layout)
    
        self.setLayout(page_layout)
        header_layout.addStretch()
        header_frame.setFixedHeight(100)

        
        # Sets geometry animatio for the forecast panel
        self.animation = QPropertyAnimation(self.horizon_frame, b"geometry")
        self.animation.setDuration(400)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        forecast_button.clicked.connect(self.toggle_header)

        
        self.full_horizon_height = self.horizon_frame.sizeHint().height()
        print(self.full_horizon_height)


    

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