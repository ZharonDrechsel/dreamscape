#!/usr/bin/env python3


from PySide6.QtWidgets import  QVBoxLayout, QWidget, QLabel, QGridLayout, QFrame, QStackedLayout, QScrollArea
from PySide6.QtWidgets import  QHBoxLayout, QTextEdit
from PySide6.QtCore import Qt, QRect, QEasingCurve
from PySide6.QtCore import  QPropertyAnimation,Signal
from PySide6.QtGui import QFontDatabase, Qt
from PySide6.QtWidgets import  QSizePolicy

from .channel import Channel
from datetime import datetime

class ActivityWindow(QFrame):
    def __init__(self, data = None):
        super().__init__()

        self.channel = Channel()
        self.data_stream = None
        
        if data:
            self.data_stream = data


        self.main_layout  = QVBoxLayout()
        self.activity_grid = QGridLayout()
        

        self.main_layout.addWidget(self.channel)
        self.show_allocations()

        self.setLayout(self.main_layout)
        self.setStyleSheet(""" QFrame {background-color: transparent; border: none}   """)
    def populate_channel(self):
        label = QLabel("This is a test widget")
        other_labe = QLabel("this is another test label")
        self.channel.main_layout.addWidget(label)
        self.channel.main_layout.addWidget(other_labe)

    def show_allocations(self, empty = False):
        if self.data_stream:
            allocations = self.data_stream.file_manager.file_cabinet.budget_folder['allocations']
            if not allocations:
                data_pending = QLabel("Information is pending...")
                data_pending.setStyleSheet("font-family: Inter; font-size: 22px; color: #4682b4; ")
                self.channel.main_layout.addWidget(data_pending)
                # row = self.makey_entry_fields(key='No Information', amount = 0., date_info= 'pending', empty = True)
                # self.channel.main_layout.addWidget(row)
                self.channel.main_layout.addStretch()
                data_pending.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
                return
            else:
                for index, allocation in enumerate(allocations, start = 0):
                    row = self.makey_entry_fields( allocation['name'], allocation['amount'], date_info=None, empty = True) 
                    self.channel.main_layout.addWidget(row)

                    
    def get_activity(self, empty = False):
        if self.data_stream:
            transactions = self.data_stream.file_manager.file_cabinet.transactions_folder['primary_transactions']
            if not transactions:
                row = self.makey_entry_fields(key='No Income', amount = 0., date_info= 'pending', empty = True)
                self.channel.main_layout.addWidget(row)
                self.channel.main_layout.addStretch()
                return
            else:
                
                for index, transaction in enumerate(transactions[:10], start = 0):
                    row = self.makey_entry_fields( transaction.description, transaction.transaction_amount, transaction.transaction_date ) 
                    self.channel.main_layout.addWidget(row)
            # self.channel.main_layout.addStretch()

    def makey_entry_fields(self, key: str, amount: float, date_info, empty = False) -> QFrame:
            """Create a row for an account with a name and an entry field"""
            date = None
            if not empty:
                date = date_info.strftime('%B %d, %y')
            else:
                date = date_info
            
            row_frame = QFrame()
            row_frame.setObjectName(key)
            row_frame.setFrameShape(QFrame.NoFrame)
            row_grid = QGridLayout()
            #row_frame.setObjectName(account.account_name)
            row_frame.setStyleSheet(
        " QFrame#{key} { background-color: #0f0f0f; border: none;}")
            
            layout = QHBoxLayout(row_frame)
            # layout.setContentsMargins(10, 10, 10, 10)
            layout.setSpacing(5)
            
            name = QLabel(key)
            name.setStyleSheet("QLabel { border: none; background-color: #0f0f0f; color: #4682b4; font-size: 20px; font-family: 'Proxima Nova'; letter-spacing: 2px; }")
            layout.addWidget(name)
            # entry_grid.addWidget(name, index, 0)
            if date:
                
                date_label = QLabel(date)
                date_label.setStyleSheet("QLabel { border: none; background-color: #0f0f0f;color: #D1D1D1; font-size: 18px; font-family: 'Proxima Nova'; }")
                layout.addWidget(date_label)
            total = QLabel(f"$ {float(amount):.2f}")
            total.setStyleSheet("QLabel { border: none; background-color: #0f0f0f; color: #D1D1D1; font-size: 18px; font-family: 'Proxima Nova'; }")
            layout.addWidget(total)

            return row_frame
    
    def close_channel(self):
        while self.channel.count():
            item = self.channel.takeAt(0)
            widget = item.widget()
            if widget:
                widget.setParent(None)
                widget.deleteLater()
        
        # Force the scroll widget to recalculate its size
        self.channel.adjustSize()
        self.channel.invalidate()