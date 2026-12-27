from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import  ( QWidget, QSizePolicy,
                            QVBoxLayout, QTextEdit, QHBoxLayout, QLineEdit, QTextBrowser )
from PySide6.QtGui import Qt, QTextFormat
from PySide6.QtCore import Signal, Qt
from PySide6.QtWebEngineWidgets import QWebEngineView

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

        # self.response_info.setReadOnly(True)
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
        # self.response_info.setReadOnly(True)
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
        # self.response_info.setReadOnly(True)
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



# class CommBrowser(QTextBrowser):
#     def mouseMoveEvent(self, event):
#         cursor = self.cursorForPosition(event.pos())
#         char_format = cursor.charFormat()

#         element_id = char_format.property(QTextFormat.ObjectIndex)

#         # OR if using anchors:
#         anchor = cursor.block().text()

#         # Trigger gesture if hovering over a card
#         if "task-card-1" in anchor:
#             self.gesture_manager.trigger("hover_primary_account")

#         super().mouseMoveEvent(event)

#     def mouseMoveEvent(self, event):
#         cursor = self.cursorForPosition(event.pos())
#         anchors = cursor.block().text()

#         if "card_primary" in anchors:
#             self.gesture_manager.trigger("hover_primary")

#         super().mouseMoveEvent(event)

# def on_hover_action(self, action):
#     mapping = {
#         "set_primary": "hover_primary_account",
#         "enter_balances": "hover_starting_balances",
#         "add_income": "hover_income_sources",
#         "review_categories": "hover_categories",
#     }

#     if action in mapping:
#         self.gesture_manager.trigger(mapping[action])

# from PySide6.QtWidgets import QTextBrowser
# from PySide6.QtCore import QUrl

# class CommBrowser(QTextBrowser):
#     def __init__(self, gesture_manager, parent=None):
#         super().__init__(parent)
#         self.gesture_manager = gesture_manager
        
#         # 1. We must turn on mouse tracking so it checks for hovers instantly
#         self.setMouseTracking(True)
        
#         # 2. Connect PySide's built-in hover signal to our function
#         self.anchorHovered.connect(self.on_anchor_hover)

#     def on_anchor_hover(self, url: QUrl):
#         # url.toString() will give you "action:set_primary", "action:start_balance", etc.
#         anchor_text = url.toString()

#         # If the mouse leaves a link, anchor_text will be empty ""
#         if not anchor_text:
#             # Optional: Tell your gesture manager the hover ended
#             return

#         # Trigger the exact gesture based on the HTML href string
#         if "set_primary" in anchor_text:
#             return "hover_primary_account"
            
#         elif "start_balance" in anchor_text:
#             return "hover_starting_balances"
            
#         elif "add_income" in anchor_text:
#             return "hover_income_sources"