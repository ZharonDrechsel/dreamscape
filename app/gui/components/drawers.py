from PySide6.QtWidgets import QFrame, QVBoxLayout, QStackedLayout, QFormLayout, QLabel, QLineEdit, QPushButton, QWidget, QHBoxLayout
from PySide6.QtCore import Signal


class Expression(QFrame):
    intent = None
    def __init__(self, title = ''):
        super().__init__()
        self.setObjectName('PlainExpression')
        
        self.drawer_layout = QVBoxLayout()
        self.setLayout(self.drawer_layout)
        self.manage_accounts_frame = QFrame()


class UpdateRequest(Expression):
    intent = 'update'
    def __init__(self, message = None):
        super().__init__("UpdateExpression")

        self.utterance = ''
        self.account_update = UpdateAccountBalance()

        self.request_account_balance_update(self.account_update)

    def share_request(self, utterance):
        self.utterance = utterance

    def request_account_balance_update(self, form : QFrame):
        # Add account-specific controls
        # self.account_label = QLabel("Update Account:")
        # self.account_entry = QLineEdit()
        # self.amount_label = QLabel("Amount:")
        # self.amount_entry = QLineEdit()
        # self.submit_button = QPushButton("Submit")

        # # Layout for form
        # form_layout = QFormLayout()
        # form_layout.addRow(self.account_label, self.account_entry)
        # form_layout.addRow(self.amount_label, self.amount_entry)

        self.drawer_layout.addWidget(form)
        # self.drawer_layout.addWidget(self.submit_button)

class UpdateAccountBalance(QFrame):
    def __init__(self):
        super().__init__()
            # Add account-specific controls
        self.update_layout = QVBoxLayout()
        self.account_label = QLabel("Update Account:")
        self.account_entry = QLineEdit()
        self.amount_label = QLabel("Amount:")
        self.amount_entry = QLineEdit()
        self.submit_button = QPushButton("Submit")

        # Layout for form
        form_layout = QFormLayout()
        form_layout.addRow(self.account_label, self.account_entry)
        form_layout.addRow(self.amount_label, self.amount_entry)
        self.update_layout.addLayout(form_layout)
        self.update_layout.addWidget(self.submit_button)
        self.setLayout(self.update_layout)

    def get_data(self):
        account = self.account_entry.text()
        amount = self.amount_entry.text()
        data = {'account' : account.strip(),
                'amount' : amount.strip()}
        return data

# class AccountManager(Drawer):
#     def __init__(self):
#         super().__init__('Account Manager')

#         self.office_env_account_entry_frame = QFrame()
#         self.office_env_account_entry_layout = QVBoxLayout()
#         self.slip_form = QFormLayout()
        
#         self.header_title = QLabel('Update Account Balances')
#         self.account_slip_label = QLabel('Update Account:')
#         self.amount_slip_label = QLabel('Total:')
#         self.submit_account_update_button = QPushButton('Submit')
#         self.account_slip_entry = QLineEdit()
#         self.amount_slip_entry = QLineEdit()
        
#         # Style labels
#         label_style = "color: #4CAF50; font-size: 22px; font-family: Georgia;"
#         self.account_slip_label.setStyleSheet(label_style)
#         self.amount_slip_label.setStyleSheet(label_style)
        

#         # Configure sizing
#         self.amount_slip_entry.setMinimumWidth(60)
#         self.account_slip_entry.setMinimumWidth(60)
#         self.account_slip_entry.setMaximumWidth(100)
#         self.amount_slip_entry.setMaximumWidth(100)

#                 # Add to form
#         self.slip_form.addRow(self.account_slip_label, self.account_slip_entry)
#         self.slip_form.addRow(self.amount_slip_label, self.amount_slip_entry)
        
#         self.drawer_layout.addLayout(self.slip_form)
#         self.office_env_account_entry_layout.addWidget(self.submit_account_update_button)
#         self.account_slip_entry.returnPressed.connect(self.amount_slip_entry.setFocus)
#         self.amount_slip_entry.returnPressed.connect(self.submit_account_update_button.setFocus)
#         self.submit_account_update_button.clicked.connect(self.submit_account_update_request)
  
#         self.office_env_account_entry_frame.setLayout(self.office_env_account_entry_layout)
#         self.office_env_account_entry_layout.addWidget(self.office_env_account_entry_frame)


# class AccountManager(Utterance):
#     role = 'update'
#     def __init__(self):
#         super().__init__("Account Manager")

#         # Add account-specific controls
#         self.account_label = QLabel("Update Account:")
#         self.account_entry = QLineEdit()
#         self.amount_label = QLabel("Amount:")
#         self.amount_entry = QLineEdit()
#         self.submit_button = QPushButton("Submit")

#         # Layout for form
#         form_layout = QFormLayout()
#         form_layout.addRow(self.account_label, self.account_entry)
#         form_layout.addRow(self.amount_label, self.amount_entry)

#         self.drawer_layout.addLayout(form_layout)
#         self.drawer_layout.addWidget(self.submit_button)

#         # Connect signals
#     #     self.submit_button.clicked.connect(self.submit_update)

#     # def submit_update(self):
#     #     account = self.account_entry.text()
#     #     amount = self.amount_entry.text()
#     #     print(f"Updating {account} with amount {amount}")


