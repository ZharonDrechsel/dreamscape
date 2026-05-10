from PySide6.QtWidgets import QWidget, QFrame, QHBoxLayout, QStackedLayout, QFormLayout, QLabel, QLineEdit, QVBoxLayout
from PySide6.QtCore import Qt, QPoint, QAbstractItemModel

from functools import partial



class AccountView(QWidget):
    def __init__(self, files):
        super().__init__()


        self.data_stream = files

        self.all_accounts_frame = QFrame()
        self.account_view_layout = QHBoxLayout(self.all_accounts_frame)
        self.top_tier_layout = QHBoxLayout()
        self.bottom_tier_layout =QHBoxLayout()
        self.accounts_stack = QStackedLayout(self.all_accounts_frame)
        # Data frames
        self.asset_account_frame = QFrame()
        self.liability_account_frame = QFrame()
        self.equity_account_frame = QFrame()
        self.income_account_frame = QFrame()
        self.expense_account_frame = QFrame()

        self.asset_account_form = QFormLayout(self.asset_account_frame)
        self.liability_account_form = QFormLayout(self.liability_account_frame)
        self.equity_account_form = QFormLayout(self.equity_account_frame)
        self.income_account_form = QFormLayout(self.income_account_frame)
        self.expense_account_form = QFormLayout(self.expense_account_frame)
        self.account_view_layout.setSpacing(5) 
        # self.asset_account_form.setFieldGrowthPolicy(QFormLayout.FieldsStayAtSizeHint)
        # self.all_accounts_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Maximum)
        # self.asset_account_frame.setSizePolicy(QSizePolicy.Maximum, QSizePolicy.Preferred)
        # # self.asset_account_frame.setMaximumWidth(500)
        # self.liability_account_frame.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        
        # self.equity_account_frame.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        
        # self.income_account_frame .setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        
        # self.expense_account_frame.setSizePolicy(QSizePolicy.MinimumExpanding, QSizePolicy.Preferred)
        self.assets_accounts= []
        self.liability_accounts = []
        self.equity_accounts = []
        self.income_accounts = []
        self.expense_accounts = []

        

        self.fill_accounts()
        
        self.accounts_ledger = [self.assets_accounts, self.liability_accounts, 
                                self.equity_accounts, self.income_accounts, self.expense_accounts]
        
        self.all_forms = [self.asset_account_form, self.liability_account_form, self.equity_account_form, 
                          self.income_account_form, self.expense_account_form]
        
        for i, (account, form) in enumerate(zip(self.accounts_ledger, self.all_forms), start = 0):
            self.set_account_labels(account, form)




        self.asset_account_frame.setObjectName('asset_frame')
        # self.asset_account_frame.setStyleSheet("QFrame#asset_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none; background-color: #9F8C76;}")
        self.asset_account_frame.setStyleSheet("QFrame#asset_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none; }")
#         self.asset_account_frame.setStyleSheet("""
#     QFrame#asset_frame {
#     background-color: #f5f0e6;   /* parchment beige */
#     border: 2px solid #5a4632;   /* leather brown */
#     border-radius: 6px;
# }
                                            
# """)


        self.liability_account_frame.setObjectName('liability_frame')
        self.liability_account_frame.setStyleSheet("QFrame#liability_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")

        self.equity_account_frame.setObjectName('equity_frame')
        self.equity_account_frame.setStyleSheet("QFrame#equity_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")

        self.income_account_frame.setObjectName('income_frame')
        self.income_account_frame.setStyleSheet("QFrame#income_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")

        self.expense_account_frame.setObjectName('expense_frame')
        self.expense_account_frame.setStyleSheet("QFrame#expense_frame { border-left: 4px inset #5a4632;border-right: 4px outset #5a4632;border-top: none;border-bottom: none;}")

        



        

        # Assemble row (give data frames stretch so entry columns keep their width)
        self.accounts_stack.addWidget(self.asset_account_frame)
        self.accounts_stack.addWidget(self.liability_account_frame)
        self.accounts_stack.addWidget(self.equity_account_frame)
        self.accounts_stack.addWidget(self.income_account_frame)
        self.accounts_stack.addWidget(self.expense_account_frame)

        self.account_view_layout.setSpacing(25) 


        self.asset_account_form.setHorizontalSpacing(25)
        self.liability_account_form.setHorizontalSpacing(25)
        self.equity_account_form.setHorizontalSpacing(25)
        self.income_account_form.setHorizontalSpacing(25)
        self.expense_account_form.setHorizontalSpacing(25)

        self.asset_account_form.setVerticalSpacing(15)
        self.liability_account_form.setVerticalSpacing(15)
        self.equity_account_form.setVerticalSpacing(15)
        self.income_account_form.setVerticalSpacing(15)
        self.expense_account_form.setVerticalSpacing(15)

        self.asset_account_form.setContentsMargins(10, 10, 10, 10)
        self.liability_account_form.setContentsMargins(10, 10, 10, 10)
        self.equity_account_form.setContentsMargins(10, 10, 10, 10)
        self.income_account_form.setContentsMargins(10, 10, 10, 10)
        self.expense_account_form.setContentsMargins(10, 10, 10, 10)

        print("Form minimum:", self.asset_account_form.minimumSize())

    def fill_accounts(self):
        # Split accounts
        accounts = self.data_stream.file_manager.file_cabinet.accounts_folder['accounts']

        for account in accounts:
            if account.account_type == 'asset':
                self.assets_accounts.append(account)
            elif account.account_type == 'liability':
                self.liability_accounts.append(account)
            elif account.account_type == 'equity':
                self.equity_accounts.append(account)
            elif account.account_type == 'income':
                self.income_accounts.append(account)
            elif account.account_type == 'expense':
                self.expense_accounts.append(account)


    def show_popup(self, name, amount):
        dialog = BalanceCard(name, amount)
        return dialog



    def set_account_labels(self, accounts_list, form):
        for account in accounts_list:
            row_frame = QFrame()
            layout = QHBoxLayout(self)
            
            label = QLabel(account.account_name)
            label.setStyleSheet( "font-family: 'Georgia'; font-size: 24px; font-weight: bold; color: #4682b4"  
)           
#             label.setStyleSheet( "font-family: 'Georgia'; font-size: 24px; font-weight: bold; color: black"  
# )
      
#             label.setStyleSheet( "font-family: 'Georgia'; font-size: 22px; color: #FFFFF0"  
# )
      
            # shadow = QGraphicsDropShadowEffect()
            # shadow.setBlurRadius(4)       # soft halo
            # shadow.setOffset(0, 0)        # centered
            # shadow.setColor(QColor("#000000"))
            # label.setGraphicsEffect(shadow)

            # label.setFixedWidth(150)
            amount = QLabel("$" + str(account.account_balance))
            # amount = QPushButton(amount_string)
            amount.setAlignment(Qt.AlignRight)
            # amount.setFixedWidth(150)
            amount.setStyleSheet("font-size: 20px; color: gold;")
            layout.addWidget(label)
            layout.addStretch()
            layout.addWidget(amount)
            row_frame.setLayout(layout)
            def make_handler(acc=account, row = row_frame):
                def handler(event):
                    print(f"Slip opened for {acc.account_name}")
                # here you can call self.openSlip(acc) or similar
                    # pop_up = partial(self.show_popup(str(account.account_name), str(account.account_balance) ) )
                    pop_up = partial(self.show_popup, acc.account_name, str(acc.account_balance))
                    popup = self.show_popup(acc.account_name, str(acc.account_balance))
                    global_pos = row.mapToGlobal(QPoint(0, row.height()))
                    popup.move(global_pos)
                    popup.show()
                    global_pos = row.mapToGlobal(QPoint(0, row.height()))
                    pop_up.move(global_pos + QPoint(2, row.height() + 100))
                   
                return handler
            row_frame.mousePressEvent = make_handler(account, row_frame)
            form.addRow(row_frame)
            
            

class AccountView(QWidget):
    def __init__(self, data = None):
        super().__init__()

        self.accounts = accounts if accounts else self.accounts = []
        self.forms = [QFormLayout() for i in self.accounts] if self.accounts else None


class FormModel(QWidget):
    def __init__(self, data = None):
        super().__init__()

        self.catagories = None
        if isinstance(data, list):
            self.catagories = 'list'

from 
class DataStreamModel(QWidget):
    _title = None
    _index = None

    def index(cls, var : any):
        return cls._index

    def __init__(self, data = None):
        self.data = data

    def _set(self):
        check = self.data





