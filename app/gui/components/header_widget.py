# transactions.py



# header_widget.py
from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout, QSizePolicy
from PySide6.QtCore import Qt

class HeaderWidget(QWidget):
    def __init__(self, text: str = "Default Header", bg_color: str = "#4682b4", parent=None):
        super().__init__(parent)
        layout = QHBoxLayout()
        #layout.setContentsMargins(20, 20, 20, 20)  # Adjust for padding

        label = QLabel(text)
        
        layout.addStretch()
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        label.setStyleSheet("""
            QLabel {
                font-size: 32px;
                font-weight: bold;
                font-family: 'Lato';
                color: #000000;
            }
        """)

        layout.addWidget(label)
        
        self.setLayout(layout)
        # self.setFixedHeight(20)
        self.setStyleSheet(f"background-color: {bg_color}; border: 0px;")
        print('this header is working')
        







# class Transactions(QWidget):
#     def __init__(self):
#         super().__init__()
#         page_layout = QVBoxLayout()
#         page_layout.addWidget(HeaderWidget("This is the transactions page"))

#         label = QLabel("Sign-In Page Loaded!")
#         page_layout.addWidget(label)

#         self.setLayout(page_layout)
        print(self.sizePolicy())
        print(self.maximumSize())
        print(self.minimumSize())
