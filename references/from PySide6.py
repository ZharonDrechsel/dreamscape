from PySide6.QtWidgets import  QVBoxLayout, QHBoxLayout, QWidget, QPushButton, QLineEdit, QGridLayout, QLabel, QScrollArea
from PySide6.QtWidgets import  QFrame,  QSizePolicy, QGraphicsOpacityEffect
from PySide6.QtCore import QSettings, Qt, QPropertyAnimation, QEasingCurve, QSize, Signal



class FixedExpenseForm(QWidget):
    intent = 'request'
    role = 'update'
    utterance = Signal(str)
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Transaction Form")
        # self.setGeometry(100, 100, 400, 300)

        
        
        self.layout = QVBoxLayout(self)   # main widget layout

        self.v_layout = QVBoxLayout()  # vertical layout for header / title area
        self.top_layer = QHBoxLayout()
        self.lower_layer = QHBoxLayout()
        self.options_layout = QVBoxLayout()
        self.entry_layout = QVBoxLayout()  # vertical arrangement for entry fields
        self.split_layout = QHBoxLayout()   #  horizonatl arrangement of widgets
        self.options_grid = QGridLayout()   #  grid display for options
        self.entry_grid = QGridLayout()     #  grid display for entries. 

        self.scroll_area = QScrollArea()
        self.scroll_layout = QVBoxLayout()
        self.scroll_widget = QFrame()

        self.entry_frame = QFrame()
        self.options_frame = QFrame()
        self.h_separator = QFrame()
        self.v_separator = QFrame()

        self.options_frame.setLayout(self.options_layout)
        self.entry_frame.setLayout(self.entry_layout)

        self.h_separator.setFrameShape(QFrame.HLine)
        self.h_separator.setLineWidth(2)
        self.v_separator.setFrameShape(QFrame.VLine)
        self.v_separator.setLineWidth(2)

    def _on_submit_clicked(self):
        self.on_submit() 
        # hook for subclasses 
    def on_submit(self): 
        pass # subclass overrides

    def fill_form(self, options):
         self.set_form_title()
         self.set_options(options)

    def set_form_title(self, title : str, message : str):
        """ Set the content of the transaction form """
        # Title
        self.card_intro = QLabel(title)
        self.card_intro.setAlignment(Qt.AlignCenter)
        self.card_intro.setStyleSheet("QLabel { color: white; font-size: 22px; font-weight: bold; font-family: 'Georgia'; }")
        self.v_layout.addWidget(self.card_intro)

        # Message
        self.card_message = QLabel(message)
        self.card_message.setAlignment(Qt.AlignCenter)
        self.card_message.setWordWrap(True)
        self.card_message.setStyleSheet("QLabel { color: white; font-size: 18px; font-family: 'Georgia'; }")
        self.v_layout.addWidget(self.card_message)

    def set_options(self, names: list):
        options = names
        self.panel_buttons = [QPushButton("\u203A") for _ in range(len(options))]

        # self.options_layout.setContentsMargins(10, 10, 0, 10)
        # self.options_layout.setSpacing(5)
        # self.options_layout.setAlignment(Qt.AlignTop)
        # self.options_grid.setSpacing(10)
        # self.options_grid.setContentsMargins(10, 10, 10, 10)

        for i, name in enumerate(options):
            self.label = QLabel(name)
            self.label.setStyleSheet("QLabel { color: white; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid;}")
            self.options_grid.addWidget(self.label, i, 0)
            self.options_grid.addWidget(self.panel_buttons[i], i, 1)
            self.panel_buttons[i].setStyleSheet("QPushButton { background-color: black; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid; }")
            self.options_grid.setRowStretch(i, 1)
            self.options_grid.setColumnStretch(i, 1)

        self.options_layout.addLayout(self.options_grid)
        self.options_layout.addStretch()
        self.options_grid.setAlignment(Qt.AlignTop)

#  ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

class Form(QWidget):

    intent = 'request'
    role = 'update'
    request = Signal(dict)

    def __init__(self, options  = [], 
                 message = {}, 
                 entries = {}, 
                 labels = {},
                 parent=None):
        super().__init__(parent)


        self.options = options
        self.message = message
        self.entries = entries
        self.labels = labels

        # self.setWindowTitle(self.message['title'])
        self.layout = QVBoxLayout(self)   # main widget layout

        self.submit = QPushButton('Submit')
        self.v_layout = QVBoxLayout()  # vertical layout for header / title area
        self.options_layout = QVBoxLayout()
        self.entry_layout = QVBoxLayout()  # vertical arrangement for entry fields
        self.split_layout = QHBoxLayout()   #  horizonatl arrangement of widgets
        self.options_grid = QGridLayout()   #  grid display for options
        self.entry_grid = QGridLayout()     #  grid display for enties. 
        self.scroll_area = QScrollArea()
        self.scroll_layout = QVBoxLayout()
        self.scroll_widget = QFrame()

        
        self.entry_frame = QFrame()
        self.options_frame = QFrame()
        self.h_separator = QFrame()
        self.v_separator = QFrame()

        self.options_frame.setLayout(self.options_layout)
        self.entry_frame.setLayout(self.entry_layout)

        self.h_separator.setFrameShape(QFrame.HLine)
        self.h_separator.setLineWidth(2)
        self.v_separator.setFrameShape(QFrame.VLine)
        self.v_separator.setLineWidth(2)

        self.build_ui()
        


    def _on_submit_clicked(self):
        self.on_submit() 
        # hook for subclasses 
    def on_submit(self): 
        pass # subclass overrides

    def get_data(self):
        pass

    def build_ui(self):
        """ Initialize the UI components """
        self.options_layout.setContentsMargins(10, 10, 0, 10)
        self.options_layout.setSpacing(5)

        # ===================================
        # left side options panel
        #===================================
        self.options_layout.addLayout(self.options_grid)
        self.options_layout.addStretch()
        self.options_grid.setAlignment(Qt.AlignTop)
        self.entry_layout.addLayout(self.entry_grid)

        # ===============================
        # card set up
        # ===============================
        self.split_layout.addWidget(self.options_frame,1)
        self.split_layout.addWidget(self.v_separator, 0)
        # self.split_layout.addWidget(self.entry_frame, 3)
        self.make_scroll_area()
        self.scroll_layout.addWidget(self.entry_frame)
        self.split_layout.addWidget(self.scroll_area)
        self.split_layout.addStretch()

        self.layout.addLayout(self.v_layout) # form header layout
        self.layout.addWidget(self.h_separator) # seperator
        self.layout.addLayout(self.split_layout)  # full horiznontal card
        self.layout.addWidget(self.submit)  # submit button
        
        self.fill()
    def fill(self):
         if self.message:
             self.set_form_title(self.message['title'], self.message['message'])
         self.set_options()
         self.set_entries()

    def set_form_title(self, title : str, message : str):
        """ Set the content of the transaction form """
        # Title
        self.card_intro = QLabel(title)
        self.card_intro.setAlignment(Qt.AlignCenter)
        self.card_intro.setStyleSheet("QLabel { color: white; font-size: 22px; font-weight: bold; font-family: 'Georgia'; }")
        self.v_layout.addWidget(self.card_intro)

        # Message
        self.card_message = QLabel(message)
        self.card_message.setAlignment(Qt.AlignCenter)
        self.card_message.setWordWrap(True)
        self.card_message.setStyleSheet("QLabel { color: white; font-size: 18px; font-family: 'Georgia'; }")
        self.v_layout.addWidget(self.card_message)

    def set_options(self):
        self.panel_buttons = [QPushButton("\u203A") for _ in range(len(self.options))]

        # self.options_layout.setContentsMargins(10, 10, 0, 10)
        # self.options_layout.setSpacing(5)
        # self.options_layout.setAlignment(Qt.AlignTop)
        # self.options_grid.setSpacing(10)
        # self.options_grid.setContentsMargins(10, 10, 10, 10)

        for i, name in enumerate(self.options):
            self.label = QLabel(name)
            self.label.setStyleSheet("QLabel { color: white; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid;}")
            self.options_grid.addWidget(self.label, i, 0)
            self.options_grid.addWidget(self.panel_buttons[i], i, 1)
            self.panel_buttons[i].setStyleSheet("QPushButton { background-color: black; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid; }")
            self.options_grid.setRowStretch(i, 1)
            self.options_grid.setColumnStretch(i, 1)




    def set_entries(self):
        """ Set up the data entry fields """

        for index,  key in enumerate(self.entries.keys(), start = 0):
            self.makey_entry_fields(key, index) 
            # print(f"row type:   {type(row)}")



    def makey_entry_fields(self, key: str, index: int) -> QFrame:
            """Create a row for an account with a name and an entry field"""
            row_frame = QFrame()
            row_frame.setStyleSheet(
        " QFrame { background-color: black; border-bottom: 2px dotted #000000; padding: 6px 0; margin-bottom: 4px;}")
            
            layout = QHBoxLayout(row_frame)
            layout.setContentsMargins(10, 10, 10, 10)
            layout.setSpacing(25)
            
            name = QLabel(key)
            name.setStyleSheet("QLabel { color: #4682b4; font-size: 20px; font-weight: bold; font-family: 'Georgia'; }")
            self.entry_grid.addWidget(name, index, 0)
            
            entry = self.entries[key]
            entry.setStyleSheet("QLineEdit { background-color: #0f0f0f; font-size: 18px; font-family: 'Georgia'; }")
            entry.setFixedHeight(30)
            entry.setFixedWidth(100)

            self.entry_grid.addWidget(entry, index, 1)
            # self.entry_grid.setRowStretch(index, 1)
            self.entry_grid.setColumnStretch(index, 1)
    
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
        self.animate_panel_in()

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
        name.setStyleSheet("QLabel { color: #4682b4; font-size: 20px; font-weight: bold; font-family: 'Georgia'; }")

        layout.addWidget(name)
        layout.addStretch()
        
        entry = QLineEdit()
        self.entry_fields[account.account_name] = entry
        entry.setPlaceholderText(f"${account.account_balance}")
        entry.setStyleSheet("QLineEdit { background-color: #0f0f0f; font-size: 18px; font-family: 'Georgia'; }")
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


class FixedExpenseUpdateRequest(Form):
    # request = Signal(dict)
    role = 'update'
    recepient = 'bills'
    def __init__(self, parent = None):
        options = ['Add', 'Delete', 'Edit'] 

        message = {"title" : 'Fiexed Expense Update', 
                   'message': 'Enter your monthly bills below'}

        entries = {'Bill Name': QLineEdit(), 
                   'Due Date': QLineEdit(), 
                   'Amount': QLineEdit()}
        
        labels = {'bill': QLabel("Bill:"), 
                  'date': QLabel("Day of Month:"), 
                  'amount': QLabel("Amount:")}



        super().__init__(options=options, message=message, entries=entries, labels=labels)
        self.setStyleSheet('''QWidget {background-color: black;}''')
        self.submit.clicked.connect(self._on_submit_clicked)

    def on_submit(self):
        data = self.get_data()
        self.request.emit(data)
    
    def get_data(self):
        if self.entries:
            bill = self.entries['Bill Name'].text()
            date = self.entries['Due Date'].text()
            amount = self.entries['Amount'].text()
            status = 'paid'
            # amount = f"{amount}%.2f"
            # print(f" data- bill:  {bill}, date:  {date},  amount: {amount}")
            data = {'role': self.role, 'recepient': self.recepient, 'data': {bill : {'amount': amount, 'date': date, 'status': status}}}
            return data
        

class NewTransactionEntryRequest(Form):
    def __init__(self, parent = None):
        
        options = ['New', 'Delete', 'Edit']

        message = {'title' : 'New Transaction Request', 'message' : "Please fill out the details below to record a new transaction."}
        
        entries = {'date': QLineEdit(), 'type': QLineEdit(), 
                        'amount': QLineEdit(), 'account': QLineEdit(), 
                        'secondary_account': QLineEdit(), 'description': QLineEdit()}
        labels = {'date': QLabel("Date:"), 'type': QLabel("Type:"), 
                       'amount': QLabel("Amount:"), 'account': QLabel("Account:"),
                       'secondary_account': QLabel("Secondary Account:"), 'description': QLabel("Description:")}
        
        super().__init__(options=options, message=message, entries=entries, labels=labels)
        self.setStyleSheet('''QWidget {background-color: red;}''')
        
        # self.fill()

# def show_transaction_form(self):
#     form = NewTransactionEntryRequest()
#     form.setParent(self.portal_widget)
#     # Animate it in
#     self.animate_form_in(form)
    
# def show_fixed_expense_form(self):
#     form = FixedExpenseUpdateRequest()
#     form.setParent(self.portal_widget)
#     # Animate it in
#     self.animate_form_in(form)

class IncomeEntryRequest(Form):
    def __init__(self, parent = None):
        
        options = ['New', 'Projecte', 'Delete', 'Edit']

        message = {'title' : 'New Transaction Request', 'message' : "Enter new and projected incomes below."}
        
        entries = {'date': QLineEdit(), 'type': QLineEdit(), 
                        'amount': QLineEdit(), 'account': QLineEdit(), 
                        'secondary_account': QLineEdit(), 'description': QLineEdit()}
        labels = {'date': QLabel("Date:"), 'type': QLabel("Type:"), 
                       'amount': QLabel("Amount:"), 'account': QLabel("Account:"),
                       'secondary_account': QLabel("Secondary Account:"), 'description': QLabel("Description:")}
        
        super().__init__(options=options, message=message, entries=entries, labels=labels)
        self.setStyleSheet('''QWidget {background-color: red;}''')

        
    def make_income_row(self, classification, income):
        """Create a row for an account with a name and an entry field"""
        row_frame = QFrame()
        #row_frame.setObjectName(account.account_name) 
        #row_frame.setStyleSheet( f"QFrame#{account.account_name} {{ " "background-color: transparent; " "border-bottom: 2px dotted #000000; " "padding: 6px 0; " "margin-bottom: 4px; " "}}" )
        safe_name = income.source.replace(" ", "_").replace("-", "_")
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
        
        name = QLabel(income.source)
        name.setStyleSheet("QLabel { color: #4682b4; font-size: 20px; font-weight: bold; font-family: 'Georgia'; }")

        layout.addWidget(name)
        layout.addStretch()
        
        entry = QLineEdit()
        self.entry_fields[income.source] = entry
        entry.setPlaceholderText(f"-----")
        entry.setStyleSheet("QLineEdit { background-color: #0f0f0f; font-size: 18px; font-family: 'Georgia'; }")
        entry.setFixedHeight(30)
        entry.setFixedWidth(80)
        layout.addWidget(entry)





        date = QLabel(income.date)
        name.setStyleSheet("QLabel { color: #4682b4; font-size: 20px; font-weight: bold; font-family: 'Georgia'; }")

        layout.addWidget(date)
        layout.addStretch()

        entry = QLineEdit()
        self.entry_fields[income.date] = entry
        entry.setPlaceholderText(f"{income.date}")
        entry.setStyleSheet("QLineEdit { background-color: #0f0f0f; font-size: 18px; font-family: 'Georgia'; }")
        entry.setFixedHeight(30)
        entry.setFixedWidth(80)
        layout.addWidget(entry)


        
        amount = QLabel(income.amount)
        name.setStyleSheet("QLabel { color: #4682b4; font-size: 20px; font-weight: bold; font-family: 'Georgia'; }")
        layout.addWidget(amount)
        layout.addStretch()

        entry = QLineEdit()
        self.entry_fields[income.amount] = entry
        entry.setPlaceholderText(f"{income.amount}")
        entry.setStyleSheet("QLineEdit { background-color: #0f0f0f; font-size: 18px; font-family: 'Georgia'; }")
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





from PySide6.QtWidgets import  QVBoxLayout, QHBoxLayout, QWidget, QPushButton, QLineEdit, QGridLayout, QLabel, QScrollArea
from PySide6.QtWidgets import  QFrame,  QSizePolicy, QGraphicsOpacityEffect
from PySide6.QtCore import QSettings, Qt, QPropertyAnimation, QEasingCurve, QSize, Signal



class FixedExpenseForm(QWidget):
    intent = 'request'
    role = 'update'
    utterance = Signal(str)
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Transaction Form")
        # self.setGeometry(100, 100, 400, 300)

        
        
        self.layout = QVBoxLayout(self)   # main widget layout

        self.v_layout = QVBoxLayout()  # vertical layout for header / title area
        self.entry_layout = QVBoxLayout()  # vertical arrangement for entry fields
        self.options_layout = QVBoxLayout()
        self.split_layout = QHBoxLayout()   #  horizonatl arrangement of widgets
        self.options_grid = QGridLayout()   #  grid display for options
        self.entry_grid = QGridLayout()     #  grid display for enties. 

        self.entry_frame = QFrame()
        self.options_frame = QFrame()
        self.h_separator = QFrame()
        self.v_separator = QFrame()

        self.options_frame.setLayout(self.options_layout)
        self.entry_frame.setLayout(self.entry_layout)

        self.h_separator.setFrameShape(QFrame.HLine)
        self.h_separator.setLineWidth(2)
        self.v_separator.setFrameShape(QFrame.VLine)
        self.v_separator.setLineWidth(2)

    def _on_submit_clicked(self):
        self.on_submit() 
        # hook for subclasses 
    def on_submit(self): 
        pass # subclass overrides

    def fill_form(self, options):
         self.set_form_title()
         self.set_options(options)

    def set_form_title(self, title : str, message : str):
        """ Set the content of the transaction form """
        # Title
        self.card_intro = QLabel(title)
        self.card_intro.setAlignment(Qt.AlignCenter)
        self.card_intro.setStyleSheet("QLabel { color: white; font-size: 22px; font-weight: bold; font-family: 'Georgia'; }")
        self.v_layout.addWidget(self.card_intro)

        # Message
        self.card_message = QLabel(message)
        self.card_message.setAlignment(Qt.AlignCenter)
        self.card_message.setWordWrap(True)
        self.card_message.setStyleSheet("QLabel { color: white; font-size: 18px; font-family: 'Georgia'; }")
        self.v_layout.addWidget(self.card_message)

    def set_options(self, names: list):
        options = names
        self.panel_buttons = [QPushButton("\u203A") for _ in range(len(options))]

        # self.options_layout.setContentsMargins(10, 10, 0, 10)
        # self.options_layout.setSpacing(5)
        # self.options_layout.setAlignment(Qt.AlignTop)
        # self.options_grid.setSpacing(10)
        # self.options_grid.setContentsMargins(10, 10, 10, 10)

        for i, name in enumerate(options):
            self.label = QLabel(name)
            self.label.setStyleSheet("QLabel { color: white; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid;}")
            self.options_grid.addWidget(self.label, i, 0)
            self.options_grid.addWidget(self.panel_buttons[i], i, 1)
            self.panel_buttons[i].setStyleSheet("QPushButton { background-color: black; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid; }")
            self.options_grid.setRowStretch(i, 1)
            self.options_grid.setColumnStretch(i, 1)

        self.options_layout.addLayout(self.options_grid)
        self.options_layout.addStretch()
        self.options_grid.setAlignment(Qt.AlignTop)

#  ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

class Form(QWidget):

    intent = 'request'
    role = 'update'
    request = Signal(dict)

    def __init__(self, options  = [], 
                 message = {}, 
                 entries = {}, 
                 labels = {},
                 parent=None):
        super().__init__(parent)


        self.options = options
        self.message = message
        self.entries = entries
        self.labels = labels

        # self.setWindowTitle(self.message['title'])
        self.layout = QVBoxLayout(self)   # main widget layout

        self.submit = QPushButton('Submit')
        self.v_layout = QVBoxLayout()  # vertical layout for header / title area
        self.options_layout = QVBoxLayout()
        self.entry_layout = QVBoxLayout()  # vertical arrangement for entry fields
        self.split_layout = QHBoxLayout()   #  horizonatl arrangement of widgets
        self.options_grid = QGridLayout()   #  grid display for options
        self.entry_grid = QGridLayout()     #  grid display for enties. 
        
        self.entry_frame = QFrame()
        self.options_frame = QFrame()
        self.h_separator = QFrame()
        self.v_separator = QFrame()

        self.options_frame.setLayout(self.options_layout)
        self.entry_frame.setLayout(self.entry_layout)

        self.h_separator.setFrameShape(QFrame.HLine)
        self.h_separator.setLineWidth(2)
        self.v_separator.setFrameShape(QFrame.VLine)
        self.v_separator.setLineWidth(2)

        self.build_ui()
        


    def _on_submit_clicked(self):
        self.on_submit() 
        # hook for subclasses 
    def on_submit(self): 
        pass # subclass overrides

    def get_data(self):
        pass

    def build_ui(self):
        """ Initialize the UI components """
        self.options_layout.setContentsMargins(10, 10, 0, 10)
        self.options_layout.setSpacing(5)

        # ===================================
        # left side options panel
        #===================================
        self.options_layout.addLayout(self.options_grid)
        self.options_layout.addStretch()
        self.options_grid.setAlignment(Qt.AlignTop)
        self.entry_layout.addLayout(self.entry_grid)

        # ===============================
        # card set up
        # ===============================
        self.split_layout.addWidget(self.options_frame,1)
        self.split_layout.addWidget(self.v_separator, 0)
        self.split_layout.addWidget(self.entry_frame, 3)
        self.split_layout.addStretch()

        self.layout.addLayout(self.v_layout) # form header layout
        self.layout.addWidget(self.h_separator) # seperator
        self.layout.addLayout(self.split_layout)  # full horiznontal card
        self.layout.addWidget(self.submit)  # submit button
        
        self.fill()
    def fill(self):
         if self.message:
             self.set_form_title(self.message['title'], self.message['message'])
         self.set_options()
         self.set_entries()

    def set_form_title(self, title : str, message : str):
        """ Set the content of the transaction form """
        # Title
        self.card_intro = QLabel(title)
        self.card_intro.setAlignment(Qt.AlignCenter)
        self.card_intro.setStyleSheet("QLabel { color: white; font-size: 22px; font-weight: bold; font-family: 'Georgia'; }")
        self.v_layout.addWidget(self.card_intro)

        # Message
        self.card_message = QLabel(message)
        self.card_message.setAlignment(Qt.AlignCenter)
        self.card_message.setWordWrap(True)
        self.card_message.setStyleSheet("QLabel { color: white; font-size: 18px; font-family: 'Georgia'; }")
        self.v_layout.addWidget(self.card_message)

    def set_options(self):
        self.panel_buttons = [QPushButton("\u203A") for _ in range(len(self.options))]

        # self.options_layout.setContentsMargins(10, 10, 0, 10)
        # self.options_layout.setSpacing(5)
        # self.options_layout.setAlignment(Qt.AlignTop)
        # self.options_grid.setSpacing(10)
        # self.options_grid.setContentsMargins(10, 10, 10, 10)

        for i, name in enumerate(self.options):
            self.label = QLabel(name)
            self.label.setStyleSheet("QLabel { color: white; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid;}")
            self.options_grid.addWidget(self.label, i, 0)
            self.options_grid.addWidget(self.panel_buttons[i], i, 1)
            self.panel_buttons[i].setStyleSheet("QPushButton { background-color: black; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid; }")
            self.options_grid.setRowStretch(i, 1)
            self.options_grid.setColumnStretch(i, 1)




    def set_entries(self):
        """ Set up the data entry fields """

        for index,  key in enumerate(self.entries.keys(), start = 0):
            self.makey_entry_fields(key, index) 
            # print(f"row type:   {type(row)}")



    def makey_entry_fields(self, key: str, index: int) -> QFrame:
            """Create a row for an account with a name and an entry field"""
            row_frame = QFrame()
            row_frame.setStyleSheet(
        " QFrame { background-color: black; border-bottom: 2px dotted #000000; padding: 6px 0; margin-bottom: 4px;}")
            
            layout = QHBoxLayout(row_frame)
            layout.setContentsMargins(10, 10, 10, 10)
            layout.setSpacing(25)
            
            name = QLabel(key)
            name.setStyleSheet("QLabel { color: #4682b4; font-size: 20px; font-weight: bold; font-family: 'Georgia'; }")
            self.entry_grid.addWidget(name, index, 0)
            
            entry = self.entries[key]
            entry.setStyleSheet("QLineEdit { background-color: #0f0f0f; font-size: 18px; font-family: 'Georgia'; }")
            entry.setFixedHeight(30)
            entry.setFixedWidth(100)

            self.entry_grid.addWidget(entry, index, 1)
            # self.entry_grid.setRowStretch(index, 1)
            self.entry_grid.setColumnStretch(index, 1)
            


class FixedExpenseUpdateRequest(Form):
    # request = Signal(dict)
    role = 'update'
    recepient = 'bills'
    def __init__(self, parent = None):
        options = ['Add', 'Delete', 'Edit'] 

        message = {"title" : 'Fiexed Expense Update', 
                   'message': 'Enter your monthly bills below'}

        entries = {'Bill Name': QLineEdit(), 
                   'Due Date': QLineEdit(), 
                   'Amount': QLineEdit()}
        
        labels = {'bill': QLabel("Bill:"), 
                  'date': QLabel("Day of Month:"), 
                  'amount': QLabel("Amount:")}



        super().__init__(options=options, message=message, entries=entries, labels=labels)
        self.setStyleSheet('''QWidget {background-color: black;}''')
        self.submit.clicked.connect(self._on_submit_clicked)

    def on_submit(self):
        data = self.get_data()
        self.request.emit(data)
    
    def get_data(self):
        if self.entries:
            bill = self.entries['Bill Name'].text()
            date = self.entries['Due Date'].text()
            amount = self.entries['Amount'].text()
            status = 'paid'
            # amount = f"{amount}%.2f"
            # print(f" data- bill:  {bill}, date:  {date},  amount: {amount}")
            data = {'role': self.role, 'recepient': self.recepient, 'data': {bill : {'amount': amount, 'date': date, 'status': status}}}
            return data
        

class NewTransactionEntryRequest(Form):
    def __init__(self, parent = None):
        
        options = ['New', 'Delete', 'Edit']

        message = {'title' : 'New Transaction Request', 'message' : "Please fill out the details below to record a new transaction."}
        
        entries = {'date': QLineEdit(), 'type': QLineEdit(), 
                        'amount': QLineEdit(), 'account': QLineEdit(), 
                        'secondary_account': QLineEdit(), 'description': QLineEdit()}
        labels = {'date': QLabel("Date:"), 'type': QLabel("Type:"), 
                       'amount': QLabel("Amount:"), 'account': QLabel("Account:"),
                       'secondary_account': QLabel("Secondary Account:"), 'description': QLabel("Description:")}
        
        super().__init__(options=options, message=message, entries=entries, labels=labels)
        self.setStyleSheet('''QWidget {background-color: red;}''')
        
        # self.fill()

# def show_transaction_form(self):
#     form = NewTransactionEntryRequest()
#     form.setParent(self.portal_widget)
#     # Animate it in
#     self.animate_form_in(form)
    
# def show_fixed_expense_form(self):
#     form = FixedExpenseUpdateRequest()
#     form.setParent(self.portal_widget)
#     # Animate it in
#     self.animate_form_in(form)

class IncomeEntryRequest(Form):
    def __init__(self, parent = None):
        
        options = ['New', 'Projecte', 'Delete', 'Edit']

        message = {'title' : 'New Transaction Request', 'message' : "Enter new and projected incomes below."}
        
        entries = {'date': QLineEdit(), 'type': QLineEdit(), 
                        'amount': QLineEdit(), 'account': QLineEdit(), 
                        'secondary_account': QLineEdit(), 'description': QLineEdit()}
        labels = {'date': QLabel("Date:"), 'type': QLabel("Type:"), 
                       'amount': QLabel("Amount:"), 'account': QLabel("Account:"),
                       'secondary_account': QLabel("Secondary Account:"), 'description': QLabel("Description:")}
        
        super().__init__(options=options, message=message, entries=entries, labels=labels)

        self.scroll_area = QScrollArea()
        self.setStyleSheet('''QWidget {background-color: red;}''')

        