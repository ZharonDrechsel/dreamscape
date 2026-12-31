
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Signal
class Data(QWidget):

    '''
        Data class serves as an account based data stream to manage and inialize data flow across the application.
        It serves as a cetranized flow for notifications, info updates, and data managemnt across the application.
        
        
    '''
   
    active = Signal(bool)    
    def __init__(self, ledger):
        """
        Parameters
        ---------
        ledger : class
            Ledger class instance for transaction and account management
        Attributes
        --------
            self.file_manager : class
                ledger class instance for transaction and account management
            self.skyline : class
                skyline class instance for header and notification managemnt
        """
        super().__init__()
        self.file_manager = ledger
  


    def initialize_data_stream(self):
        self.active.emit(True)
        
    def access_files(self, file):
        return getattr(self.file_manager, file, None)
    
    
    def get_account_balances(self):
        account_balances = self.file_manager.get_account_balances() if self.file_manager else {}
        display_balances = {"checking": account_balances.get("checking", 0.00),
                            "savings": account_balances.get("savings", 0.00),
                            'cash': account_balances.get("cash", 0.00)}
        return display_balances

    def get_transactions(self):
        my_transactions = self.file_manager.file_cabinet.transactions_folder['transactions']
        return my_transactions

        # Load transactions from the database



# class Data(QObject):
#     _instance = None
#     dataChanged = Signal(dict)   # <-- your self-made signal

#     def __new__(cls):
#         if cls._instance is None:
#             cls._instance = super().__new__(cls)
#             QObject.__init__(cls._instance)  # initialize QObject
#             cls._instance.data = {}
#         return cls._instance

#     def update_data(self, new_data):
#         self.data.update(new_data)
#         self.dataChanged.emit(self.data)   # emit signal when data changes