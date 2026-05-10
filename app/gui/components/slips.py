from PySide6.QtWidgets import QWidget, QDialog, QFrame, QHBoxLayout, QVBoxLayout, QLabel, QPushButton
from PySide6.QtWidgets import QDialogButtonBox, QLineEdit
from PySide6.QtCore import Signal


class BalanceCard(QDialog):
    test = Signal(bool)
    def __init__(self, account : str, amount : str, parent = None):
        super().__init__(parent)
        self.setWindowTitle("Update Balance")
        self.setModal(True) 
        self.setGeometry(0, 0, 800, 200)
        self.account_name = account
        self.account_balance = amount

        self.card_frame = QFrame()
        self.card_frame.setObjectName('card_frame')
        self.card_frame.setStyleSheet( """ QFrame#card_frame { border-bottom: 2px #000000; background-color: black;}""")
        self.card_layout = QHBoxLayout()
        self.card_frame.setLayout(self.card_layout)
        self.account_label = QLabel(self.account_name) if self.account_name else QLabel(' ')
        self.balance_entry = QLineEdit()
        self.balance_entry.setStyleSheet(""" QLineEdit {background-color: black;}""")
        self.balance_entry.setPlaceholderText(self.account_balance) if self.account_balance else self.balance_entry.setPlaceholderText('0')
        self.dialogue_layout = QVBoxLayout()

        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self.set_signal)  # OK clicked
        self.button_box.rejected.connect(self.reject)  # Cancel clicked)

        self.card_layout.addWidget(self.account_label)
        # self.card_layout.addStretch()
        self.card_layout.addWidget(self.balance_entry)
        self.dialogue_layout.addWidget(self.card_frame)
        self.dialogue_layout.addWidget(self.button_box)
        self.setLayout(self.dialogue_layout)

    def set_signal(self):
        self.test.emit(True)


class RowWidget(QFrame):
    def __init__(self, label_text, amount_text, parent=None):
        super().__init__(parent)
        self.setStyleSheet("background: transparent; border: none;")
        layout = QHBoxLayout(self)
        label = QLabel(label_text)
        label.setStyleSheet("color: #4682b4; font: bold 24px;")
        amount = QLabel(amount_text)
        amount.setStyleSheet("color: white; font: 24px;")
        layout.addWidget(label)
        layout.addStretch()
        layout.addWidget(amount)