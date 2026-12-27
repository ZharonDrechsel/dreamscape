#!/usr/bin/env python3


from PySide6.QtWidgets import  QVBoxLayout, QWidget, QLabel, QGridLayout, QFrame, QStackedLayout, QScrollArea
from PySide6.QtWidgets import  QHBoxLayout, QTextEdit
from PySide6.QtCore import Qt, QRect, QEasingCurve
from PySide6.QtCore import  QPropertyAnimation,Signal, QSize
from PySide6.QtGui import QFontDatabase, Qt
from PySide6.QtWidgets import  QSizePolicy, QGraphicsOpacityEffect

from .channel import Channel
from datetime import datetime

class ActivityWindow(QFrame):
    def __init__(self, data = None, parent = None):
        super().__init__(parent)

        self.channel = Channel()
        self.data_stream = None
        self.owner = parent
        
        if data:
            self.data_stream = data


        self.main_layout  = QVBoxLayout()
        self.activity_grid = QGridLayout()
        

        self.main_layout.addWidget(self.channel)
        # self.show_allocations()
        self.main_layout.setSpacing(25)
        self.setLayout(self.main_layout)
        self.setStyleSheet(""" QFrame {background-color: transparent; border-top: 1px outset #d3a1c0;}   """)
    
    def set_activity(self, name,  data):
        print(f"Activity setting the channel for {name}")
        if name == "user_information":
            self.show_user_information(data)


    def populate_channel(self, name,  data):
        print(f"Activity setting the channel for {name}")
        if name == "user_information":
            self.show_user_information(data)
            return
        if name == "allocations":
            self.show_allocations(data)
            return
        if name == "recent_activity":
            self.set_activity(data)
            return



    def show_allocations(self, data:dict):
        self.close_channel()
        if self.data_stream:
            allocations = data
            if not allocations:
                self.create_empty_label()
                return
            else:
                label = QLabel("Allocated Expenses")
                label.setStyleSheet("""
                    QLabel {
                        background-color: transparent;
                        color: #4682b4;
                        font-size: 22px;
                        font-family: 'Nexa';
                                    padding-bottom: 5px;
                    }
                """)
                self.channel.main_layout.addWidget(label)
                for index, allocation in enumerate(allocations, start = 0):
                    row = self.makey_entry_fields( allocation['name'], allocation['amount'], date_info=None, empty = True) 
                    self.channel.main_layout.addWidget(row)

    def create_empty_label(self):
        data_pending = QLabel("Information is pending...")
        data_pending.setStyleSheet("font-family: Inter; font-size: 22px; color: #4682b4; ")
        self.channel.main_layout.addWidget(data_pending)
        self.channel.main_layout.addStretch()
        data_pending.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
            

    def get_activity(self, empty = False):
        if self.data_stream:
            transactions = self.data_stream.file_manager.file_cabinet.transactions_folder['primary_transactions']
            if not transactions:
                row = self.makey_entry_fields(key='No Income', amount = 0., date_info= 'pending', empty = True)
                self.channel.main_layout.addWidget(row)
                self.channel.main_layout.addStretch()
                return
            else: 

                self.header_label = QLabel("Allocated Expenses")
                self.header_label.setObjectName("alocations_header")
                self.header_label.setStyleSheet(""" QLabel { background-color: white; color: #4682b4; font-size: 22px; font-family: 'Nexa'; }""")
                self.channel.main_layout.addWidget(self.header_label)
                for index, transaction in enumerate(transactions[:10], start = 0):
                    row = self.makey_entry_fields( transaction.description, transaction.transaction_amount, transaction.transaction_date ) 
                    self.channel.main_layout.addWidget(row)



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
            row_frame.setStyleSheet(
        f" QFrame#{key} {{ background-color: #0f0f0f; border: none;}}")
            
            layout = QHBoxLayout(row_frame)
            layout.setSpacing(5)
            
            name = QLabel(key)
            name.setStyleSheet("QLabel { border: none; background-color: transarent; color: #cebe2a; font-size: 20px; font-family: 'Nexa'; letter-spacing: 2px; }")
            layout.addWidget(name)
            
            if date:
                date_label = QLabel(date)
                date_label.setStyleSheet("QLabel { border: none; background-color: transarent; color: #ce332a; font-size: 18px; font-family: 'Nexa'; }")
                layout.addWidget(date_label)
            total = QLabel(f"$ {float(amount):.2f}")
            total.setStyleSheet("QLabel { border: none; background-color: transarent; color: #4682b4; font-size: 18px; font-family: 'Nexa'; }")
            layout.addWidget(total)
            return row_frame
    
    def close_channel(self):
        while self.channel.count():
            item = self.channel.takeAt(0)
            widget = item.widget()
            if widget:
                widget.setParent(None)
                widget.deleteLater()
        self.channel.adjustSize()
        self.channel.invalidate()

    def show_user_information(self, user):
        my_layout = QVBoxLayout()
        my_frame = QFrame()
        my_frame.setLayout(my_layout)
        # print(f"setting user string for display:  {str(user)}")
        display = QLabel(str(user))
        display.setStyleSheet(f"QLabel {{ border: none; background-color: transparent; color: #4682b4; font-size: 18px; font-family: 'Morseo'; }}")
        my_layout.addWidget(display)
        my_frame.setMinimumHeight(200)
        # self.channel.main_layout.addWidget(my_frame)
        self.fade_in(my_frame)
    
    def fade_in(self, widget, duration=600): 
        effect = QGraphicsOpacityEffect(widget) 
        widget.setGraphicsEffect(effect) 
        anim = QPropertyAnimation(effect, b"opacity") 
        anim.setDuration(duration) 
        anim.setStartValue(0) 
        anim.setEndValue(1) 
        self.channel.main_layout.addWidget(widget)
        anim.start()
        # self.anim_group = QSequentialAnimationGroup()
        # self.anim_group.addAnimation(anim)

        # Add a second animation to resize the widget
        # resize_animation = QPropertyAnimation(self.forms_container, b"size")
        # resize_animation.setEndValue(QSize(800, 500))
        # resize_animation.setDuration(700)
        # self.anim_group.addAnimation(resize_animation)

        # self.anim_group.start()
        widget._fade_anim = anim # keep reference
        widget.setAttribute(Qt.WA_TransparentForMouseEvents, False)
        # self.forms_container.setStyleSheet("QFrame {background: #0e121b; border: 1px ridge #0f0f0f;}")
        # self.forms_open = not self.forms_open
        # widget.raise_()
        # self.forms_container.setGraphicsEffect(None)   
    
    # def mousePressEvent(self, event):
    #     self._drag_start = event.globalPos()
    #     self._start_geo = self.geometry()
    #     self.move(event.x(), event.y())

    # def mouseMoveEvent(self, event):
    #     if self.owner:
    #         size = self.size()
    #         x = QSize()
    #         self.setParent(self.owner)
    #         self.raise_()
    #         self.show()
    #     delta = event.globalPos() - self._drag_start
    #     self.setGeometry(self._start_geo.adjusted(0, 0, delta.x(), delta.y()))


# #### fixed in place widget
#     def mouseMoveEvent(self, event):
#         if self.owner:
#             size = self.size()
#             x = QSize()
#             self.setParent(self.owner)
#             self.raise_()
#             self.show()
#         delta = event.globalPos() - self._drag_start
#         self.setGeometry(self._start_geo.adjusted(0, 0, delta.x(), delta.y()))
# #### fixed sized movable widget
#     def mouseMoveEvent(self, event):
#         if self.owner:
#             size = self.size()
#             x = QSize()
#             self.setParent(self.owner)
#             self.raise_()
#             self.show()
#         delta = event.globalPos() - self._drag_start
#         self.setGeometry(self._start_geo.adjusted(delta.x(), delta.y(), 0, 0))



    # def collapse(self):
    #     self.setParent(self._original_parent)
    #     self._original_parent.layout().insertWidget(self._original_index, self)
    #     self.show()

    # def mousePressEvent(self, event):
    #     self._original_parent = self.parent()
    #     self._original_index = self._original_parent.layout().indexOf(self)
    #     pos = self.mapTo(stack, QPoint(0, 0))
    #     self.setParent(stack)
    #     self.setGeometry(pos.x(), pos.y(), self.width(), self.height())
    #     self.raise_()
    #     self.show()
    #     self._drag_start = event.globalPos()
    #     self._start_geo = self.geometry()