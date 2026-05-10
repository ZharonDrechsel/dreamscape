from PySide6.QtWidgets import QFrame, QVBoxLayout, QMenu, QTextEdit, QStackedLayout, QFormLayout, QLabel, QLineEdit, QPushButton, QWidget, QHBoxLayout
from PySide6.QtCore import Signal, Qt, QPoint
from .drawers import UpdateRequest
class OfficeEnvironment(QFrame):
    """
    The Office Environment Module. Created as a professional envirnement for account and 
    transaction management  The Office environeent communicates actions to update, etc.

    """
    utterance = Signal(str)

    def __init__(self):
        super().__init__()
        self.office_environment_layout = QVBoxLayout() # full layout for the environment
        self.office_env_header_layout = QHBoxLayout()  #only for the header
        self.info_layout = QVBoxLayout() # I' not entriely sure.
        self.response_info = QLabel()
        self.response_layout = QHBoxLayout()
        self.layers = QStackedLayout()
        self.accounting_drawer = UpdateRequest()
        self.header_title = QLabel("Office Space")
        self.header_title.setStyleSheet("""QLabel {color: lightblue; font-size: 24px; font-family: Georgia;}""")
        self.office_environment_layout.addWidget(self.header_title)

        self.set_options()
        
        # self.message_label = ("Use the query bar to make requests or open environments.\n" \
        #                             "For example you can:\n" \
        #                             "-- update account balances\n" \
        #                             "-- enter new transactions\n" \
        #                             "-- maage budget\n" \
        #                             "\n" \
        #                             "Or enter 'options' to explore each environment. ")
        # self.response_info.setText(self.message_label)
        # self.response_info.setStyleSheet("""QLabel {color: #118C4F; font-size: 18px; font-family: Georgia; font-style: italics;}""")
        self.response_info.setWordWrap(True)
        # self.drawers.addWidget(self.message_label)
        self.office_environment_layout.addLayout(self.info_layout)
        self.office_environment_layout.addWidget(self.response_info)
        self.setLayout(self.office_environment_layout)

        self.accounting_drawer.account_update.submit_button.clicked.connect(self.submit_account_update_request)

        # self.set_layout()
        # self._account_balance_entry()
        
    def process_submission(self, role : str, recipient : str, message : str):
        utterance = f"#{role}@{recipient}>>{message}"
        print("You're submit button is functioning....")
    def _account_balance_entry(self):
    #             # Create form fields
    #     self.office_env_account_entry_frame = QFrame()
    #     self.office_env_account_entry_layout = QVBoxLayout()
    #     self.slip_form = QFormLayout()
        
    #     self.header_title = QLabel('Update Account Balances')
    #     self.account_slip_label = QLabel('Update Account:')
    #     self.amount_slip_label = QLabel('Total:')
    #     self.submit_account_update_button = QPushButton('Submit')
    #     self.account_slip_entry = QLineEdit()
    #     self.amount_slip_entry = QLineEdit()
        
    #     # Style labels
    #     label_style = "color: #4CAF50; font-size: 22px; font-family: Georgia;"
    #     self.account_slip_label.setStyleSheet(label_style)
    #     self.amount_slip_label.setStyleSheet(label_style)
        

    #     # Configure sizing
    #     self.amount_slip_entry.setMinimumWidth(60)
    #     self.account_slip_entry.setMinimumWidth(60)
    #     self.account_slip_entry.setMaximumWidth(100)
    #     self.amount_slip_entry.setMaximumWidth(100)

    #             # Add to form
    #     self.slip_form.addRow(self.account_slip_label, self.account_slip_entry)
    #     self.slip_form.addRow(self.amount_slip_label, self.amount_slip_entry)
        
    #     self.office_env_account_entry_layout.addLayout(self.slip_form)
    #     self.office_env_account_entry_layout.addWidget(self.submit_account_update_button)
    #     self.account_slip_entry.returnPressed.connect(self.amount_slip_entry.setFocus)
    #     self.amount_slip_entry.returnPressed.connect(self.submit_account_update_button.setFocus)
    #     self.submit_account_update_button.clicked.connect(self.submit_account_update_request)
  
    #     self.office_env_account_entry_frame.setLayout(self.office_env_account_entry_layout)
        self.info_layout.addWidget(self.accounting_drawer)
        # self.intro_label = ("type hing: search 'show accounts' for a full chart of accounts")
        # self.response_info.setText(self.intro_label)

    def submit_account_update_request(self):
        self.intent = self.accounting_drawer.intent
        data = self.accounting_drawer.account_update.get_data()
        account = data['account']
        amount = data['amount']
        utterance = f"#{self.intent}~accounts>>balances({account}, {amount})"
        self.utterance.emit(utterance)

    def set_layout(self):
        self.header_title = QLabel("Office Space")
        self.header_title.setStyleSheet("""QLabel {color: lightblue; font-size: 24px; font-family: Georgia;}""")
        self.message_label = QLabel("Use the query bar to select one of the options below")
        self.message_label.setStyleSheet("""QLabel {color: #118C4F; font-size: 18px; font-family: Georgia; font-style: italics;}""")
        
        self.office_env_header_layout.addWidget(self.header_title)
        self.office_env_header_layout.addStretch()

        self.office_environment_layout.addLayout(self.office_env_header_layout)
        self.office_environment_layout.addWidget(self.message_label)

    
    def set_options(self):
        self.options_frame = QFrame()
        self.options_layout = QVBoxLayout()
        self.options_row_one = QHBoxLayout()
        self.options_row_two = QHBoxLayout()


        self.options_frame.setLayout(self.options_layout)
        self.manage_accounts_button = QPushButton('Manage my accounts')
        self.manage_transactions_button = QPushButton('Manage my transactions')
        self.manage_accounts_button.clicked.connect(lambda: self.show_options(self.manage_accounts_button))
        self.manage_transactions_button.clicked.connect(lambda: self.show_options(self.manage_transactions_button))
        self.options_row_one.addWidget(self.manage_accounts_button)
        self.options_row_one.addWidget(self.manage_transactions_button)
        self.options_layout.addLayout(self.options_row_one)
        self.options_frame.setLayout(self.options_layout)
        self.office_environment_layout.addWidget(self.options_frame)

    def show_options(self, button):
        # self.drawers.setCurrentIndex(index)    
        # Use the button's position as the anchor
        pos = button.mapToGlobal(QPoint(0, button.height()))
        self.open_options(pos)

    # def mousePressEvent(self, event):
    #     if event.button() == Qt.RightButton:
    #         # Call your menu builder
    #         self.open_options(event.pos())
    def open_options(self, pos):
        self.menu = QMenu(self)
        self.update_accounts = self.menu.addAction("Update account balances")
        self.update_accounts.triggered.connect(self.account_update_request)
        self.menu.addAction("View account ledger")
        self.menu.addAction("Add new account")
        # self.menu.exec_(self.mapToGlobal(pos))
        self.menu.move(pos)
        self.menu.show()
       
    def account_update_request(self):
        # self.drawers.setCurrentIndex(1)
        
        self.intro_label = ("type hing: search 'show accounts' for a full chart of accounts")
        self.response_info.setText(self.intro_label)
        self.info_layout.addWidget(self.accounting_drawer)

    def remove_widget(self, widget):
        """Remove the widget from the layout and delete it."""
        self.layout.removeWidget(widget)


class PopupMenuExample(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySide6 Popup Menu Example")
        self.setGeometry(200, 200, 300, 200)

        # Button to trigger popup menu
        self.button = QPushButton("Show Menu", self)
        self.button.setGeometry(100, 80, 100, 30)
        self.button.clicked.connect(self.show_popup_menu)