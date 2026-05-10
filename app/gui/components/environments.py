from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import  ( QWidget, QSizePolicy,  QStackedWidget, 
                            QVBoxLayout, QTextEdit, QHBoxLayout, QFrame, 
                            QLabel, QLineEdit, QPushButton, QTextBrowser )
from PySide6.QtGui import Qt, QTextOption, QFontMetrics
from PySide6.QtCore import Signal, Qt, QPropertyAnimation, QRect, QEasingCurve

class Environments(QWidget):

    send = Signal(str)

    def __init__(self):
        super().__init__()

        
    def send_message(self, message):
        pass

    def receive_message(self, message):
        pass
        



class OfficeEnvironment(Environments):

    send = Signal(str)

    def __init__(self):
        super().__init__()
    
        self.interaction_window = QueryLineEdit()
        self.interactive_layout = QVBoxLayout()
        self.response_info = QTextBrowser()
        self.request_layout = QHBoxLayout()

        self.interaction_window.setText('Communications are active')

        self.response_info.setReadOnly(True)
        self.interaction_window.returnPressed.connect(self.send_message)
        self.interaction_window.setSizePolicy(
    QSizePolicy.Expanding,
    QSizePolicy.Fixed
)
    def send_message(self):
        query = self.interaction_window.text().strip()
        self.send.emit(query)


class LibraryEnvironment(Environments):
    send = Signal(str)
    def __init__(self):
        super().__init__()
    
        self.interaction_window = QueryLineEdit()
        self.interactive_layout = QVBoxLayout()
        self.response_info = QTextBrowser()
        self.request_layout = QHBoxLayout()

        self.interaction_window.setMaximumHeight(80)
        self.interaction_window.setMinimumHeight(75)
        self.interaction_window.setStyleSheet("QLineEdit {font-size: 22px; background-color: #0f0f0f; border: none;}")
        self.interaction_window.setText('Communications are active')
        self.setObjectName('LBenvironment')
        # self.setStyleSheet("""
        #     QFrame#environment {
        #         border: 2px solid white;
        #         border-radius: 20px;
        #     }
        # """)

        # self.response_info.setStyleSheet("QTextBrowser {background-color: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1, stop: 0 #c1c1c1, stop: 1 transparent}")
        self.response_info.setReadOnly(True)
        self.interaction_window.setSizePolicy(
    QSizePolicy.Expanding,
    QSizePolicy.Fixed
)


        self.interaction_window.returnPressed.connect(self.send_message)

    def send_message(self):
        query = self.interaction_window.text().strip()
        self.interaction_window.clear()
        self.send.emit(query)


class LivingRoomEnvironment(Environments):
    send = Signal(str)
    def __init__(self):
        super().__init__()
    
        self.interaction_window = QueryLineEdit()
        self.interactive_layout = QVBoxLayout()
        self.response_info = QTextBrowser()
        self.request_layout = QHBoxLayout()

        self.interaction_window.setMaximumHeight(80)
        self.interaction_window.setMinimumHeight(75)
        self.interaction_window.setStyleSheet("QLineEdit {font-size: 22px; background-color: #0f0f0f; border: none;}")
        self.interaction_window.setText('Communications are active')
        self.setObjectName('LRenvironment')
        # self.setStyleSheet("""
        #     QFrame#environment {
        #         border: 2px solid white;
        #         border-radius: 20px;
        #     }
        # """)

        # self.response_info.setStyleSheet("QTextBrowser {background-color: qlineargradient(x1: 0, y1: 0, x2: 0, y2: 1, stop: 0 #c1c1c1, stop: 1 transparent}")
        self.response_info.setReadOnly(True)
        self.interaction_window.setSizePolicy(
    QSizePolicy.Expanding,
    QSizePolicy.Fixed
)


        self.interaction_window.returnPressed.connect(self.send_message)

    def send_message(self):
        query = self.interaction_window.text().strip()
        self.interaction_window.clear()
        self.send.emit(query)


class CommandInput(QTextEdit):
    returnPressed = Signal()
    def keyPressEvent(self, event):
        if event.key() in (Qt.Key_Return, Qt.Key_Enter):
            self.returnPressed.emit()
            return
        super().keyPressEvent(event)

class QueryLineEdit(QLineEdit):
    def focusInEvent(self, event):
        self.clear()
        super().focusInEvent(event)



