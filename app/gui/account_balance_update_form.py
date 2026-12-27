from PySide6.QtWidgets import  QVBoxLayout, QHBoxLayout, QWidget, QPushButton, QLineEdit, QGridLayout, QLabel, QScrollArea
from PySide6.QtWidgets import  QFrame,  QSizePolicy, QGraphicsOpacityEffect
from PySide6.QtCore import QSettings, Qt, QPropertyAnimation, QEasingCurve

from ..accounting import statements



class AccountBalanceUpdateForm(QFrame):
    role = 'revise'
    target = 'accounting'
    form_id = 1
    """ Update form for changing all account balances in one go """
    def __init__(self, parent=None):
        super().__init__(parent)

        # Persistent settings
        self.settings = QSettings("MyApp", "AccountBalanceUpdate")
        
        self.load_settings()

        # ============== Root layout ============================== #

        self.main_layout = QVBoxLayout(self)
        self._h_layout = QVBoxLayout()
        self.split_layout = QHBoxLayout()
        self.scroll_area = QScrollArea()
        self.scroll_layout = QVBoxLayout()
        self.scroll_widget = QWidget()

        self.split_layout.setSpacing(10)
        self.main_layout.addLayout(self._h_layout)

        self.entry_fields = {} # storage for all entry fields for accessing later
        self.update_accounts_button = QPushButton("Update")

        # Separatorsn
        self.h_separator = QFrame()
        self.h_separator.setFrameShape(QFrame.HLine)
        self.h_separator.setLineWidth(2)

        self.v_separator = QFrame()
        self.v_separator.setFrameShape(QFrame.VLine)
        self.v_separator.setLineWidth(2)

        # Account type labels + buttons
        self.account_types = {
            "asset": QLabel("Assets"),
            "liability": QLabel("Liabilities"),
            "equity": QLabel("Equities"),
            "income": QLabel("Revenues"),
            "expense": QLabel("Expenses")
        }

        for label in self.account_types.values():
            label.setStyleSheet("QLabel { font-size: 18px; font-weight: bold; font-family: 'Nexa'; }")

        self.panel_buttons = [QPushButton("\u203A") for _ in range(len(self.account_types))]
        print("checking panel button text:")
        print(self.panel_buttons)

        self.main_layout.addLayout(self._h_layout)
        # Build UI
        self.init_ui()
        self.fill_card()
        self.make_scroll_area()

        self.split_layout.addWidget(self.update_accounts_button)
        self.main_layout.addStretch()

    # -------------------------
    # Settings
    # -------------------------
    def load_settings(self):
        self.balance = self.settings.value("balance", 0.0, type=float)
        self.currency = self.settings.value("currency", "USD", type=str)

    def save_settings(self):
        self.settings.setValue("balance", self.balance)
        self.settings.setValue("currency", self.currency)

    # -------------------------
    # UI Construction
    # -------------------------
    def init_ui(self):
        """ Initialize the UI components """
        # Card container
        self.card_layout = QVBoxLayout()

        self.card_layout.setContentsMargins(10, 10, 0, 10)
        self.card_layout.setSpacing(5)
        self.card_layout.setAlignment(Qt.AlignTop)
     
    
        # Title
        self.card_intro = QLabel("Account Balance Update")
        self.card_intro.setAlignment(Qt.AlignCenter)
        self.card_intro.setStyleSheet("QLabel { color: white; font-size: 22px; font-weight: bold; font-family: 'Georgia'; }")
        self._h_layout.addWidget(self.card_intro)

        # Message
        self.card_message = QLabel("Choose the account type to update the balance")
        self.card_message.setAlignment(Qt.AlignCenter)
        self.card_message.setWordWrap(True)
        self.card_message.setStyleSheet("QLabel { color: white; font-size: 18px; font-family: 'Georgia'; }")
        self._h_layout.addWidget(self.card_message)

        # Top separator
        self.top_separator = QFrame()
        self.top_separator.setFrameShape(QFrame.HLine)
        self.top_separator.setFrameShadow(QFrame.Sunken)
        self.top_separator.setLineWidth(2)
        self.top_separator.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        self.main_layout.addWidget(self.top_separator)

        self.main_layout.addLayout(self.split_layout)
    
    
    def fill_card(self):
        # Account type grid
        self.option_layout = QGridLayout()
        self.card_layout = QVBoxLayout()

        self.card_layout.setContentsMargins(10, 10, 0, 10)
        self.card_layout.setSpacing(5)
        self.card_layout.setAlignment(Qt.AlignTop)
        self.option_layout.setSpacing(10)
        self.option_layout.setContentsMargins(10, 10, 10, 10)

        for i, (name, label) in enumerate(self.account_types.items()):
            self.option_layout.addWidget(label, i, 0)
            print("now setting up the buttons for the layout")
            self.option_layout.addWidget(self.panel_buttons[i], i, 1)
            self.panel_buttons[i].setStyleSheet("QPushButton { color: #D1D1D1; background-color: transparent; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid; }")
            self.option_layout.setRowStretch(i, 1)
            self.option_layout.setColumnStretch(i, 1)
            self.panel_buttons[i].setFixedSize(30, 30)
        self.card_layout.addLayout(self.option_layout)

        # Bottom separator
        self.card_layout.addWidget(self.h_separator, 1, Qt.AlignCenter)
        self.split_layout.addLayout(self.card_layout)
        self.split_layout.addWidget(self.v_separator)
    

    def update_balance(self):
        """ """
        new_balance = float(input("Enter new balance: "))
        self.balance = new_balance
        self.balance_label.setText(f"Balance: {self.balance} {self.currency}")
        self.save_settings()

    def show_account_update_fields(self, classification, accounts=None):
        """Logic to display update fields for the selected account type"""
        self.clear_scroll_area() 
        if not accounts: 
            self.scroll_layout.addWidget(QLabel("No accounts available")) 
            return
        for account in accounts: 
            if account.account_type == classification:
                row = self.make_account_row(account.account_type, account) 
                print(f"row type:   {type(row)}")
                self.scroll_layout.addWidget(row)
        # self.animate_panel_in()

    def make_account_row(self, classification, account):
        """Create a row for an account with a name and an entry field"""
        row_frame = QFrame()
        #row_frame.setObjectName(account.account_name) 
        #row_frame.setStyleSheet( f"QFrame#{account.account_name} {{ " "background-color: transparent; " "border-bottom: 2px dotted #000000; " "padding: 6px 0; " "margin-bottom: 4px; " "}}" )
        safe_name = account.account_name.replace(" ", "_").replace("-", "_")
        row_frame.setObjectName(safe_name)
        # row_frame.setStyleSheet( f"QFrame#{safe_name} {{ " "background-color: transparent; " "border-bottom: 2px dotted #000000; " "padding: 6px 0; " "margin-bottom: 4px; " "}}" )
        row_frame.setStyleSheet(
    f"QFrame#{safe_name} {{"
    "  background-color: transparent;"
    "  border-bottom: 2px dotted #000000;"
    "  padding: 6px 0;"
    "  margin-bottom: 4px;"
    "}"
)
        layout = QHBoxLayout(row_frame)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        name = QLabel(account.account_name)
        name.setStyleSheet("QLabel { color: #4682b4; font-size: 20px; font-weight: bold; font-family: 'Nexa'; }")

        layout.addWidget(name)
        layout.addStretch()
        
        entry = QLineEdit()
        self.entry_fields[account.account_name] = entry
        entry.setPlaceholderText(f"${account.account_balance}")
        entry.setStyleSheet("QLineEdit { background-color: #0f0f0f; font-size: 18px; font-family: 'Nexa'; }")
        entry.setFixedHeight(30)
        entry.setFixedWidth(80)
        layout.addWidget(entry)

        return row_frame

    def make_scroll_area(self):
        """Create a scrollable area for the account update fields"""
        self.scroll_area.setStyleSheet("QScrollArea { border: none; background-color: transparent; }")
        self.scroll_area.setWidgetResizable(True)  # Important: allows resizing with window
        self.scroll_widget.setStyleSheet("QWidget { background-color: transparent; }")
        self.scroll_widget.setLayout(self.scroll_layout)
        self.scroll_area.setWidget(self.scroll_widget)
        self.split_layout.addWidget(self.scroll_area)
        self.split_layout.setStretchFactor(self.scroll_area, 1)  # Make it take

    def clear_scroll_area(self):
        self.entry_fields.clear()  
        while self.scroll_layout.count():
            item = self.scroll_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def animate_panel_in(self): # fade the content, not the scroll area self.opacity = QGraphicsOpacityEffect() self.scroll_widget.setGraphicsEffect(self.opacity) self.opacity.setOpacity(0.0) self.fade = QPropertyAnimation(self.opacity, b"opacity") self.fade.setDuration(300) self.fade.setStartValue(0.0) self.fade.setEndValue(1.0) self.fade.start()
        self.opacity = QGraphicsOpacityEffect()
        self.scroll_widget.setGraphicsEffect(self.opacity)
        self.opacity.setOpacity(0.0)
        self.fade = QPropertyAnimation(self.opacity, b"opacity")
        self.fade.setDuration(300)
        self.fade.setStartValue(0.0)
        self.fade.setEndValue(1.0)
        self.fade.start()

    def pass_data(self, accounts = None):
        
        updates = {self.form_id : {'command': self.role, "target": "accounts", 'receiver': self.target, 'intent': f"{self.role}_accounts"}}
        names = []
        amounts = []
        entries = {}
        data = {}

        if self.entry_fields:
            for field, entry in self.entry_fields.items():
                entry_amount = entry.text()
                print("getting entry amount: ", entry_amount)
                if entry_amount != "":
                    names.append(field)
                    amounts.append(entry_amount.strip())
                # if accounts:
                #     for account in accounts:
                #         if field == account.account_name:
                #             entry.setPlaceholderText(f"${account.account_balance}")
        data["account_name"] = names
        data["float_value"] = amounts
        # updates['data'] = {k: v for k, v in entries.items() if v.strip() != ""}
        updates[self.form_id]['data'] = data
        # entries['data'] = data
        return updates

