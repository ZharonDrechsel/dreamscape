from PySide6.QtWidgets import   QVBoxLayout, QHBoxLayout, QWidget, QPushButton, QLineEdit, QGridLayout, QLabel, QScrollArea
from PySide6.QtWidgets import  QFrame, QSizePolicy, QGraphicsOpacityEffect, QDateEdit, QComboBox
from PySide6.QtCore import Qt, QPropertyAnimation,  Signal, QDate

from PySide6.QtGui import QFont
from datetime import date as pydate
from datetime import datetime, date



# class FixedExpenseForm(QWidget):
#     intent = 'request'
#     role = 'update'
#     utterance = Signal(str)
#     def __init__(self, parent=None):
#         super().__init__(parent)
#         self.setWindowTitle("Transaction Form")
#         # self.setGeometry(100, 100, 400, 300)

        
        
#         self.layout = QVBoxLayout(self)   # main widget layout

#         self.v_layout = QVBoxLayout()  # vertical layout for header / title area
        
#         self.options_layout = QVBoxLayout()
#         self.entry_layout = QVBoxLayout()  # vertical arrangement for entry fields
#         self.split_layout = QHBoxLayout()   #  horizonatl arrangement of widgets
#         self.options_grid = QGridLayout()   #  grid display for options
#         self.entry_grid = QGridLayout()     #  grid display for entries. 

#         self.scroll_area = QScrollArea()
#         self.scroll_layout = QVBoxLayout()
#         self.scroll_widget = QFrame()

#         self.entry_frame = QFrame()
#         self.options_frame = QFrame()
#         self.h_separator = QFrame()
#         self.v_separator = QFrame()

#         self.options_frame.setLayout(self.options_layout)
#         self.entry_frame.setLayout(self.entry_layout)

#         self.h_separator.setFrameShape(QFrame.HLine)
#         self.h_separator.setLineWidth(2)
#         self.v_separator.setFrameShape(QFrame.VLine)
#         self.v_separator.setLineWidth(2)

#     def _on_submit_clicked(self):
#         self.on_submit() 
#         # hook for subclasses 
#     def on_submit(self): 
#         pass # subclass overrides

#     def fill_form(self, options):
#          self.set_form_title()
#          self.set_options(options)

#     def set_form_title(self, title : str, message : str):
#         """ Set the content of the transaction form """
#         # Title
#         self.card_intro = QLabel(title)
#         self.card_intro.setAlignment(Qt.AlignCenter)
#         self.card_intro.setStyleSheet("QLabel { color: white; font-size: 22px; font-weight: bold; font-family: 'Georgia'; }")
#         self.v_layout.addWidget(self.card_intro)

#         # Message
#         self.card_message = QLabel(message)
#         self.card_message.setAlignment(Qt.AlignCenter)
#         self.card_message.setWordWrap(True)
#         self.card_message.setStyleSheet("QLabel { color: white; font-size: 18px; font-family: 'Georgia'; }")
#         self.v_layout.addWidget(self.card_message)

#     def set_options(self, names: list):
#         options = names
#         self.panel_buttons = [QPushButton("\u203A") for _ in range(len(options))]

#         # self.options_layout.setContentsMargins(10, 10, 0, 10)
#         # self.options_layout.setSpacing(5)
#         # self.options_layout.setAlignment(Qt.AlignTop)
#         # self.options_grid.setSpacing(10)
#         # self.options_grid.setContentsMargins(10, 10, 10, 10)

#         for i, name in enumerate(options):
#             self.label = QLabel(name)
#             self.label.setStyleSheet("QLabel { color: white; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid;}")
#             self.options_grid.addWidget(self.label, i, 0)
#             self.options_grid.addWidget(self.panel_buttons[i], i, 1)
#             self.panel_buttons[i].setStyleSheet("QPushButton { background-color: black; font-size: 20px; font-weight: bold; font-family: 'Georgia'; border: 0px solid; }")
#             self.options_grid.setRowStretch(i, 1)
#             self.options_grid.setColumnStretch(i, 1)

#         self.options_layout.addLayout(self.options_grid)
#         self.options_layout.addStretch()
#         self.options_grid.setAlignment(Qt.AlignTop)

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
        self.panel_buttons = []
        # self.setWindowTitle(self.message['title'])
        self.layout = QVBoxLayout(self)   # main widget layout
        self.selection = None

        self.submit = QPushButton('Submit')
        self.v_layout = QVBoxLayout()  # vertical layout for header / title area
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
        self.h_separator.setLineWidth(1)
        self.v_separator.setFrameShape(QFrame.VLine)
        self.v_separator.setLineWidth(1)
        # self.setMaximumHeight(200)        
        self.build_ui()
        for classification, button in zip(self.options, self.panel_buttons):
            button.clicked.connect(lambda _, c=classification: self.change_options(c))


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
        # self.entry_layout.addLayout(self.entry_grid)

        # ===============================
        # card set up
        # ===============================
        self.split_layout.addWidget(self.options_frame,1)
        self.split_layout.addWidget(self.v_separator, 0)
        # self.split_layout.addWidget(self.entry_frame, 3)
        self.make_scroll_area()
        # self.scroll_layout.addWidget(self.entry_frame)
        self.split_layout.addWidget(self.scroll_area, 3)
        # self.split_layout.addStretch()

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
        self.card_intro.setStyleSheet("QLabel { color: #d1d1d1; font-size: 22px; font-weight: bold; font-family: 'Nexa'; }")
        self.v_layout.addWidget(self.card_intro)

        # Message
        self.card_message = QLabel(message)
        self.card_message.setAlignment(Qt.AlignCenter)
        self.card_message.setWordWrap(True)
        self.card_message.setStyleSheet("QLabel { color: #d1d1d1; font-size: 18px; font-family: 'Nexa'; }")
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
            self.label.setStyleSheet("QLabel { color: #d1d1d1; font-size: 20px; font-weight: bold; font-family: 'Nexa'; border: 0px;}")
            self.options_grid.addWidget(self.label, i, 0)
            self.options_grid.addWidget(self.panel_buttons[i], i, 1)
            self.panel_buttons[i].setStyleSheet("QPushButton { background-color: transparent; font-size: 20px; font-weight: bold; font-family: 'Nexa'; border: 0px; }")
            self.options_grid.setRowStretch(i, 1)
            self.options_grid.setColumnStretch(i, 1)




    def set_entries(self):
        """ Set up the data entry fields """

        for index,  key in enumerate(self.labels.keys(), start = 0):
            row = self.makey_entry_fields(key, index) 
            self.scroll_layout.addWidget(row)
            # print(f"row type:   {type(row)}")

    def change_options(self, catecgory: str):
        pass

    def makey_entry_fields(self, key: str, index: int) -> QFrame:
            """Create a row for an account with a name and an entry field"""
            row_frame = QFrame()
            # entry_grid = QGridLayout()
            #row_frame.setObjectName(account.account_name)
            row_frame.setStyleSheet(
        " QFrame { background-color: #0e121b; border-bottom: 2px dotted #000000; padding: 6px 0; margin-bottom: 4px;}")
            font = QFont()
            font.setPointSize(14)
            layout = QHBoxLayout(row_frame)
            layout.setContentsMargins(10, 10, 10, 10)
            layout.setSpacing(25)
            entry = None
            name = QLabel(key)
            name.setStyleSheet("QLabel { color: #4682b4; font-size: 20px; font-weight: bold; font-family: 'Nexa'; }")
            layout.addWidget(name)
            # entry_grid.addWidget(name, index, 0)
            if key.lower() == 'account':
                entry = QComboBox()
                entry.setEditable(True)
                if entry.isEditable():
                    entry.setFont(font) 
            elif key == 'type':
                entry = QComboBox()
                entry.addItems([ "purchase", "transfer", "payment", "income", "deposit", "withdrawal", "refund", "interest", "fee" ])
                entry.setEditable(True)
                if entry.isEditable():
                    entry.setFont(font) 
                
                # entry.currentTextChanged.connect(lambda value, k=key: self.change_entry_selection(k))
                entry.currentTextChanged.connect(self.change_entry_selection)

            elif key == 'category':
                entry = QComboBox()
                entry.setEditable(True)
                if entry.isEditable():
                    entry.setFont(font) 
            elif key in ['date', 'due_date', 'date_expected']:
                
                entry = QDateEdit()
                entry.setCalendarPopup(True)
                entry.setDate(QDate.currentDate())
                entry.setFont(font) 
            else:
                entry = QLineEdit()
                entry.setFont(font) 

            if entry: #and ( isinstance(entry, QComboBox) or isinstance(entry, QDateEdit) ):
                self.entries[key] = entry
                entry.setObjectName('key')
                entry.setStyleSheet(" entry#key { background-color: #0e121b; foreground-color: #d1d1d1; font-size: 18px; font-family: 'Nexa'; }")
                # entry.setFixedHeight(30)
                # entry.setFixedWidth(100)
                layout.addWidget(entry)
            # else:
            #     self.entries[key] = entry
            #     entry.setObjectName('key')
            #     entry.setStyleSheet(" entry#key { background-color: #0f0f0f; font-size: 18px; font-family: 'Georgia'; }")
            #     entry.setFixedHeight(30)
            #     entry.setFixedWidth(100)
            #     layout.addWidget(entry)

            return row_frame
    

    def make_account_row(self, classification, account):
        pass

    def make_scroll_area(self):
        """Create a scrollable area for the account update fields"""
        self.scroll_area.setStyleSheet("QScrollArea { border: none; background-color: transparent; }")
        self.scroll_area.setWidgetResizable(True)  # Important: allows resizing with window
        self.scroll_widget.setStyleSheet("QWidget { background-color: #0e121b; }")
        self.scroll_widget.setLayout(self.scroll_layout)
        self.scroll_area.setWidget(self.scroll_widget)


    def change_entry_selection(self):
        pass


    def clear_scroll_area(self):
        while self.scroll_layout.count():
            item = self.scroll_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.setParent(None)
                widget.deleteLater()
        
        # Force the scroll widget to recalculate its size
        self.scroll_widget.adjustSize()
        self.scroll_layout.invalidate()

    def show_account_update_fields(self, data = None):
        """Logic to display update fields for the selected account type"""
        self.clear_scroll_area() 
        if not data: 
            self.scroll_layout.addWidget(QLabel("No data available")) 
            return
        
        for index, value in enumerate(data, start=0): 
            row = self.makey_entry_fields(value, index)
            self.scroll_layout.addWidget(row)
        


    def animate_panel_in(self): 
        from PySide6.QtWidgets import QApplication
        # Force layout to complete BEFORE animating
        self.scroll_widget.updateGeometry()
        self.scroll_layout.activate()
        QApplication.processEvents()  # Critical: let Qt finish layout
        
        # Now animate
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
    role = 'create'
    receiver = 'accounting'
    def __init__(self, parent = None, formatted = False):
        options = ['Add', 'Delete', 'Edit'] 
        delete = ['bill_name', 'due_date', 'payment']
        message = {"title" : 'Fiexed Expense Up.date', 
                   'message': 'Enter your monthly bills below'}
        
        entries = {}

        labels = {'bill_name': QLabel("Bill:"), 
                  'due_date': QLabel("Day of Month:"), 
                  'payment': QLabel("Amount:"),
                  'routing': QLabel("Routing #:"),
                  'recurrence': QLabel("Recurrence:"),
                  'recurrence_interval': QLabel("Recurrence Interval:")}



        super().__init__(options=options, message=message, entries=entries, labels=labels)
        self.setStyleSheet('''QWidget {background-color: transparent;}''')
        if formatted:
            self.setStyleSheet(""" QWidget {background-color: transparent}""")
        self.selection = 'New'
        self.submit.clicked.connect(self._on_submit_clicked)
  

    def on_submit(self):
        data = self.get_data()
        self.request.emit(data)
    
    def _on_submit_clicked(self):
        self.on_submit()

    def change_options(self, option : str):

        if option == 'Add':
            self.selection == 'New'
            all_fields = list(self.labels.keys())
            self.show_account_update_fields( data = all_fields)
        if option == 'Delete':
            self.selection = 'Delete'
            test = ['bill_name', 'due_date', 'payment']
            self.show_account_update_fields( data = test)
        if option == 'Edit':
            self.selection = 'Edit'
            pass


    def get_data(self):
        if self.entries:
            if self.selection == 'New':
  

                
                bill = self.entries['bill_name'].text()
                date = self.entries['due_date']
                amount = self.entries['payment'].text()
                routing = self.entries['routing'].text()
                recurrence = self.entries['recurrence'].text()
                recurrence_interval = self.entries['recurrence_interval'].text()

                status = 'unpaid'

                if isinstance(date, QDateEdit): 
                    formatted_date = date.date().toString("MM/dd/yyyy") 
                elif isinstance(date, pydate): 
                    formatted_date = datetime.strftime(date, "%m/%d/%Y") 
                else: 
                    formatted_date = date.text()


                data = {"routing" : {1:{'role': self.role, 'receiver': self.receiver, "target": "expenses", "intent" : f"{self.role}_expenses", 'option': 'Delete'}},
                        'data': {'name': [bill], 'amount': [amount], 'date': [formatted_date], "routing": [routing], "recurrence": [recurrence], "recurrence_interval": [recurrence_interval]}}

                for entry in self.entries.values(): 
                    if isinstance(entry, QDateEdit):
                        entry.setDate(QDate.currentDate())
                    else:
                        entry.setText("")
                return data
            
            if self.selection == 'Delete':


                if isinstance(date, QDateEdit): 
                    formatted_date = date.date().toString("MM/dd/yyyy") 
                elif isinstance(date, pydate): 
                    formatted_date = datetime.strftime(date, "%m/%d/%Y") 
                else: 
                    formatted_date = date.text()
                    
                bill = self.entries['bill_name'].text()
                date = self.entries['due_date']
                amount = self.entries['payment'].text()
                data = {"routing" : {1:{'role': self.role, 'receiver': self.receiver, "intent" : f"{self.role}_expenses", 'option': 'Delete'}},
                        'data': {'name': [bill], 'amount': [amount], 'date': [date]}}
                for entry in self.entries.values(): 
                    entry.setText("")
                return data
            if self.selection == 'Edit':

                bill = self.entries['name'].text()
                date = self.entries['due_date'].text()
                amount = self.entries['payment'].text()
                routing = self.entries['routing'].text()
                recurrence = self.entries['recurrence'].text()
                recurrence_interval = self.entries['recurrence_interval'].text()

       
                data = {"routing" : {1:{'role': self.role, 'receiver': self.receiver, "intent" : f"{self.role}_expenses", 'option': 'Edit'}},
                        'data': {bill : {'amount': [amount], 'date': [date], 'status': [status], 'routing': [routing], 'recurrence':[recurrence], 'recurrence_interval': recurrence_interval}}}
                
                for entry in self.entries.values(): 
                    if isinstance(entry, QDateEdit):
                        entry.setDate(QDate.currentDate())
                    else:
                        entry.setText("")
                return data
            
        for entry in self.entries.values(): 
                if isinstance(entry, QDateEdit):
                    entry.setDate(QDate.currentDate())
                else:
                    entry.setText("")
        return None
        
class AllocationCreationForm(Form):
    role = 'create'
    receiver = 'budgeting'
    target = 'allocations' 

    def __init__(self, parent  = None):
        options = ['New Allocation', 'Delete Allocation', 'Edit Allocation']
        message = {'title' : 'Allocation Creation Reques', 'message' : 'Create, edit, or delete allocations in the form below'}
        entries = {}
        labels = {'name' : QLabel('Allocation Name'), 'importance' : QLabel('Allocation Type'), 'frequency' : QLabel('Frequency'), 'amount': QLabel('Amount')}

        super().__init__(options=options, message=message, entries=entries, labels=labels)
        self.setStyleSheet('''QWidget {background-color: #0e123b;}''')
        self.selection = 'New Allocation'
        self.submit.clicked.connect(self._on_submit_clicked)


    def on_submit(self):
        data = self.get_data()
        self.request.emit(data)



    def _on_submit_clicked(self):
        self.on_submit()


    def change_options(self, option : str):
        if option == 'New Allocation':
            self.selection == 'New Allocation'
            all_fields = list(self.labels.keys())
            self.show_account_update_fields( data = all_fields)
        if option == 'Delete Allocation':
            self.selection = 'Delete  Allocation'
            test = ['date', 'type', 'amount']
            self.show_account_update_fields( data = test)
        if option == 'Edit':
            self.selection = 'Edit'
            pass

    def get_data(self):
        if self.entries:
            if self.selection == 'New Allocation':
                name = self.entries['name'].text()
                necessity = self.entries['importance'].text()
                frequency = self.entries['frequency'].text()
                amount = self.entries['amount'].text()

                data = {1:{'role': self.role, 'intent': f"{self.role}_{self.target}", 'receiver': self.receiver, 'target': self.target, 'data': {'name': [name], 'frequency': [frequency], 'necessity': [necessity], 'float_amount': [amount]}}}
                for entry in self.entries.values(): entry.setText("")
                return data
    


class NewTransactionEntryRequest(Form):
    role = 'create'
    target = 'transactions'
    def __init__(self, parent = None):
        
        options = ['New', 'Delete', 'Edit']

        message = {'title' : 'New Transaction Request', 'message' : "Please fill out the details below to record a new transaction."}
        entries = {}
        # entries = {'date': QLineEdit(), 'type': QLineEdit(), 
        #                 'amount': QLineEdit(), 'account': QLineEdit(), 
        #                 'secondary_account': QLineEdit(), 'description': QLineEdit()}
        labels = {'date': QLabel("Date:"), 'type': QLabel("Type:"), 
                       'amount': QLabel("Amount:"), 'account': QLabel("Account:"),
                       'category': QLabel("Secondary Account:"), 'description': QLabel("Description:")}
        
        super().__init__(options=options, message=message, entries=entries, labels=labels)
        self.setStyleSheet('''QWidget {background-color: #0f0f0f;}''')
        self.selection = 'New'
        self.submit.clicked.connect(self._on_submit_clicked)

    def on_submit(self):
        data = self.get_data()
        self.request.emit(data)


    def _on_submit_clicked(self):
        self.on_submit()

    def change_entry_selection(self, k):
        self.entries['category'].clear()
        self.entries['account'].clear()
        if k == 'transfer':
            self.entries['account'].addItems(['checking', 'savings', 'business'])
            self.entries['category'].addItems(['checking', 'savings', 'business'])
        if k == 'deposit':
            self.entries['category'].addItems(['salary', 'sales_revenue', 'tax_returns', 'rent_income', 'capital_gains', 'interest', 'commissions_and_bonuses', 'other', 'cash_deposit'])
            self.entries['account'].addItems(['checking', 'savings', 'business']) 
        elif k == 'withdrawal':
            self.entries['category'].addItems(['withdrawal', 'owners_draw'])
            self.entries['account'].addItems(['checking', 'savings', 'business', 'investments'])
        elif k == 'purchase':
            self.entries['account'].addItems(['checking', 'savings', 'business'])
            self.entries['category'].addItems([
'grocery',
'transportation',
'education',
'medical',
'entertainment',
'miscellaneous',
'dining',
'travel'
])
        
           
        elif k == 'payment':
            self.entries['account'].addItems(['checking', 'savings', 'business'])
            self.entries['category'].addItems(['rent',
'internet',
'phone',
'insurance',
'cable',
'utilities',
'maintenance_and_repairs',
'transportation',
'education',
'medical',
'property_tax',
'vehicle_expense',
'supplies_expense',
'office_equipment_expense',
'production_equipment_expense',
'electronics_expense',
'property_expense',
'miscellaneous',
'payroll_tax',
'wages',
'advertising_and_marketing',
'travel',
'bank_fees',
'professional_fees'])

            


    def change_options(self, option : str):
        if option == 'New':
            self.selection == 'New'
            all_fields = list(self.labels.keys())
            self.show_account_update_fields( data = all_fields)
        if option == 'Delete':
            self.selection = 'Delete'
            test = ['date', 'type', 'amount']
            self.show_account_update_fields( data = test)
        if option == 'Edit':
            self.selection = 'Edit'
            pass


    def get_data(self):
        if self.entries:
            if self.selection == 'New':
                date = self.entries['date']
                t_type = self.entries['type']
                amount = self.entries['amount'].text()
                account = self.entries['account']
                category = self.entries['category']
                description = self.entries['description'].text()

                formatted_date = None
                structured_date = None
                from datetime import date as pydate
                from datetime import datetime

                if isinstance(date, QDateEdit): 
                    formatted_date = date.date().toString("MM/dd/yyyy") 
                    structured_date = datetime.strptime(formatted_date, '%m/%d/%Y')
                elif isinstance(date, pydate): 
                    formatted_date = datetime.strftime(date, "%m/%d/%Y") 
                else: 
                    formatted_date = date.text()
                print(f"Souce:    {self}   transactino form"   )
                print(self.entries)
                selected_type = None
                primary_account = None
                secondary_account = None
                account_type = None
                
                if isinstance(t_type, QComboBox):
                    selected_type = t_type.currentText()
                else:
                    selected_type = entry.text()
                if isinstance(account, QComboBox):
                    primary_account = account.currentText()
                else:
                    primary_account = entry.text()
                print(type(category), isinstance(category, QComboBox))
                if isinstance(category, QComboBox):
                    category_name = category.currentText()
                    print(repr(category_name))
                    if category_name == 'cash_deposit':
                        account_type = 'cash_transfer'
                        secondary_account = 'cash'
                    else:
                        if selected_type == 'deposit':
                            account_type = 'income'
                            secondary_account = 'cash'
                        else:
                            account_type = category_name
                            secondary_account = category_name

                        
                else:
                    secondary_account = entry.text()
                
                data = {1 :{'role': self.role, 'receiver': 'accounting', 'target': self.target, 'intent': f"{self.role}_{self.target}", 
                        'data': {
                            'date': [formatted_date if formatted_date else datetime.strftime(date.today(), '%m/%d/%Y')],
                        'float_value': [amount], 'account_name': [primary_account, category_name], 'transaction_type': [selected_type],
                        'secondary_account': [secondary_account], 'description': [description], 'account_type': [account_type]}}}
                for entry in self.entries.values(): #
                    if isinstance(entry, QLineEdit): 
                        entry.setText("") 
                    elif isinstance(entry, QDateEdit): 
                        entry.setDate(QDate.currentDate()) # or a blank date if you prefer 
                    elif isinstance(entry, QComboBox): 
                        entry.setCurrentIndex(0)
                        
                return data
            
            if self.selection == 'Delete':
                date = self.entries['date'].text()
                t_type = self.entries['type'].text()
                amount = self.entries['amount'].text()
                data = {1:{'role': self.role, 'receiver': self.target,
                     'data':  {'transaction_type': [selected_type], 
                        'account_name': [account, secondary_account],
                        'date': [date], 
                        'amount': [amount],
                        'account_type': [category],
                        'description': [description]}}}
            for entry in self.entries.values(): 
                if isinstance(entry, QDateEdit):
                    entry.setDate(QDate.currentDate())
                else:
                    entry.setText("")
            return data
        for entry in self.entries.values(): 
                if isinstance(entry, QDateEdit):
                    entry.setDate(QDate.currentDate())
                else:
                    entry.setText("")
        return None
 
class GoalUdateRequest(Form):
    role = 'revise'
    receiver = 'budgeting'
    def __init__(self, parent = None):
        options = ['New Goal', 'Update Goal', 'Delete Goal', 'Goal Category']
        message = {'title' : 'Goal Update Request', 'message' : "Set new goals and goal dates below."}
        entries = {}
        labels = {'amount': QLabel('Amount'), 'date': QLabel('Goal Date'), 'goal_category': QLabel('Goal Category')}
        super().__init__(options=options, message=message, entries=entries, labels=labels)

        self.setStyleSheet('''QWidget {background-color: #0218c5;}''')
        self.selection = 'New Goal'
        self.submit.clicked.connect(self._on_submit_clicked)

    def _on_submit_clicked(self):
        self.on_submit()


    def change_options(self, option : str):
        print(f"Option selected:  {option}")
        if option == 'New Goal':
            self.selection = 'New Goal'
            all_fields = list(self.labels.keys())
            self.show_account_update_fields( data = all_fields)
        if option == 'Delete Goal':
            self.selection = 'Delete Goal'
            all_fields = list(self.labels.keys())
            self.show_account_update_fields( data = all_fields)
        if option == 'Delete':
            pass
        if option == 'Edit':
            pass

    def on_submit(self):
        data = self.get_data()
        self.request.emit(data)

    def get_data(self):
        amount = self.entries['amount'].text()
        date = self.entries['date'].text()
        goal_category = self.entries['goal_category'].text()

        data = {1:{'role': self.role, 'receiver': self.receiver, 'target': 'goal' ,'data': {'goal_category': [goal_category], 'float_amount': [amount], 'date': [date]}}}
        for entry in self.entries.values(): entry.setText("")
        return data
    


class IncomeEntryRequest(Form):
    role = 'create'
    receiver = 'accounting'
    def __init__(self, parent = None):
        
        options = ['New', 'Projected', 'Delete', 'Edit']
        
        message = {'title' : 'New Transaction Request', 'message' : "Enter new and projected incomes below."}
        entries = {}
        
        labels = {'source': QLabel("Source:"), 'date_expected': QLabel("Expected Date:"), 'income_type': QLabel("Income Type:"),
                       'gross_amount': QLabel("Gross:"), 'net_amount': QLabel("Net:"), 'is_recurring': QLabel("Is Recurring:"), 'routing': QLabel("Routing #:"),
                       'recurrence': QLabel("Recurrence:"), 'recurrence_interval': QLabel("Recurrence Interval:"),
                       'payment_method': QLabel("Paymentd Method:"), 'auto_deposit': QLabel("Auto Deposit:")}
        
        self.projected = ['source', 'date_expected', 'gross_amount', 'net_amount', 'is_recurring', 'routing']
        
        super().__init__(options=options, message=message, entries=entries, labels=labels)
        self.setStyleSheet('''QWidget {background-color: #0218c5;}''')
        self.selection = 'New'
        self.submit.clicked.connect(self._on_submit_clicked)


    def _on_submit_clicked(self):
        self.on_submit()


    def change_options(self, option : str):
        print(f"Option selected:  {option}")
        if option == 'Projected':
            self.selection = 'Projected'
            # for item in self.projected:
            #     print(item)
            self.show_account_update_fields( data = self.projected)
        if option == 'New':
            self.selection = 'New'
            all_fields = list(self.labels.keys())
            self.show_account_update_fields( data = all_fields)
        if option == 'Delete':
            pass
        if option == 'Edit':
            pass

    def on_submit(self):
        data = self.get_data()
        self.request.emit(data)

    def get_data(self):
        if self.entries:
            if self.selection == 'Projected':
                date_expected = self.entries['date_expected']
                source = self.entries['source'].text()
                gross_amount = self.entries['gross_amount'].text()
                net_amount = self.entries['net_amount'].text()
                is_recurring = self.entries['is_recurring'].text()
                routing = self.entries['routing'].text()
                classification = self.entries['income_type'].text()
                
                if isinstance(date_expected, QDateEdit): 
                    formatted_date = date_expected.date().toString("MM/dd/yyyy") 
                elif isinstance(date_expected, pydate): 
                    formatted_date = datetime.strftime(date_expected, "%m/%d/%Y") 
                else: 
                    formatted_date = date_expected.text()

                data = {"routing" : {1:{'role': self.role, 'recepient': self.receiver, 'target': 'income', 'intent': 'create_income'}},
                        'data': { 'source': [source], 'date': [formatted_date], 
                        "gross_amount": [gross_amount], "net_amount": [net_amount], 
                        'is_recurring': is_recurring, 'routing': [routing], 'account_type': [classification]}}
                        
                for entry in self.entries.values(): entry.setText("")
                return data
            

            if self.selection == 'New':
                date_expected = self.entries['date_expected']
                source = self.entries['source'].text()
                gross_amount = self.entries['gross_amount'].text()
                net_amount = self.entries['net_amount'].text()
                is_recurring = self.entries['is_recurring'].text()
                recurrence = self.entries['recurrence'].text()
                recurrence_interval = self.entries['recurrence_interval'].text()
                payment_method = self.entries['payment_method'].text()
                auto_deposit = self.entries['auto_deposit'].text()
                routing = self.entries['routing'].text()
                classification = self.entries['income_type'].text()


                if isinstance(date_expected, QDateEdit): 
                    formatted_date = date_expected.date().toString("MM/dd/yyyy") 
                elif isinstance(date_expected, pydate): 
                    formatted_date = datetime.strftime(date_expected, "%m/%d/%Y") 
                else: 
                    formatted_date = date_expected.text()
                data = {"routing" : {1:{'role': self.role, 'recepient': self.receiver, 'target': 'income', 'intent': 'create_income'}}, 
                        'data': {  'source': [source],
                        'date': [formatted_date], "gross_amount": [gross_amount], "net_amount": [net_amount], 'is_recurring': [is_recurring], 'routing': [routing],
                        'recurrence': [recurrence], 'recurrence_interval': [recurrence_interval], 'status': ['unpaid'],
                        'payment_method': [payment_method],'auto_deposit': [auto_deposit], 'account_type': [classification]}}
                    
                for entry in self.entries.values(): 
                    if isinstance(entry, QDateEdit):
                        entry.setDate(QDate.currentDate())
                    else:
                        entry.setText("")
                return data
            for entry in self.entries.values(): 
                    if isinstance(entry, QDateEdit):
                        entry.setDate(QDate.currentDate())
                    else:
                        entry.setText("")
            return None
        





