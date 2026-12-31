
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Signal, QTimer
from .gui.components.communications import Communications
from .response import Response

from .gui.display_packages import OVERVIEW_PACKAGE
import re
import logging

logging.basicConfig(
    filename='dreamscape_routing.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class Data(QWidget):

    '''
    The Data Manager Module. This module is responsible for managing the data flow and communication across 
    the application. It serves as a central hub for routing messages, managing state, and facilitating 
    communication between the user interface and the system departments.

    Notes
    -----
    - The Data Manager is designed to be flexible and adaptable to various types of messages and interactions.
    - It maintains the state of ongoing processes and ensures that messages are routed to the appropriate departments
    - The module also handles notifications and updates to the user interface based on the outcomes of operations.
        - The Data Manager is intended to be the primary interface for communication between the user and the system, 
        abstracting away the complexities of the underlying processes and providing a streamlined experience.        
        
    '''

    # communications = Communications()

    active = Signal(bool)

    # ----- System Signals ------

    update_system_data = Signal(bool)  # refresh gui displays after data updates
    notification = Signal(str)  # general notification signal
    page_display = Signal(str)  # refresh signal for transaction ledger and account balance displays
    
    # ----- Department Specific Signals ------

    system_request = Signal(str)
    accounting_request = Signal(list)
    budgeting_request = Signal(object)
    logistics_request = Signal(object)
    budget_operations = Signal(object)
    primary_account = Signal(str)
    formatted = Signal(str)
    # ----- Operation Flow Signals ------
    
    resume = Signal()           # unoperationlal I think, need to check
    confirmation = Signal(bool)  # Emits a boolean confirmation for modal quesitons
    follow_up = Signal(bool)     # Emits a follow up signal, might be obsolete, or may become the new method of follow -ups
    # finalize = Signal(tuple)     # emits a tupole to finalize an operation - needs work.

    # I need to figure out what these are for. 

    response = Signal(str)
    reprocess = Signal(dict)
    user_preference = Signal(object)
    request = Signal(dict)
    new_entry = Signal(dict)
    set_environment = Signal(bool)
    update_activity = Signal(str, object)
    accounting_follow_up = Signal(str)
    budgeting_follow_up = Signal(str)
    #  ---- State Management Attributes ----

    resolved = True         # Flag for resolved state of an operation
    process_active = False  # Flag for active processes. When true, messages will be routed to the active department until the process is finalized.
    interaction = None      # Stores the current interaction context for ongoing processes
    data_flag = False       # Flag for data related operations that require follow up information
    initialized = False     # Flag for data stream initialization state

    articulate = Signal(bool)
    
    update_follow_up = Signal(str)
    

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
            self.pending : bool
                flag for pending operations that require follow up information
            self.comm : communications class instance for managing the communication flow across the application

        
        """
        super().__init__()


        self.file_manager = ledger
        self.pending = False
        self.active_department = None
        self.comm = None
        
        
    # -----------  Data Stream Initialization and Communication Methods -----------

    def initialize_data_stream(self):
        """Sets datastream to an active state and emis a signal for unknown reason at the time."""
        self.active.emit(True)
        self.initialized = True
        print(f"data stream initialized -- {self.initialized}")




    def open_communications(self, comm):
        self.comm = comm
        comm.communicate.connect(self.receive)
        comm.display_content.connect(self.display_message)


    def process_follow_up(self, response:str):
        if self.department:
            if self.department == "accounting":
                self.update_follow_up.emit(response)



    def update_environment(self):
        if self.initialized:
            self.set_environment.emit(True)


    def get_last_transaction(self):
        return self.file_manager.file_cabinet.end_of_transactions
    

    def set_primary(self, account_name:str):
        self.primary_account.emit(account_name)
    # -----------  Data Retrieval Methods -----------

    
    def get_account_balances(self):
        """Retrieves account balances from the file manager and formats them for display."""
        account_balances = self.file_manager.get_account_balances() if self.file_manager else {}
        display_balances = {"checking": account_balances.get("checking", 0.00),
                            "savings": account_balances.get("savings", 0.00),
                            'cash': account_balances.get("cash", 0.00)}
        return display_balances




    def get_transactions(self):
        """Retrieves transactions from the file manager - primary transactions."""
        my_transactions = self.file_manager.get_primary()
        return my_transactions
    



    def request_total_expenses(self):
        """Requests the total expenses from the file manager."""
        expenses = self.file_manager.get_all_expenses()
        return sum(expenses)
    

    def post_Html_message(self, message:str):
        print("received html")
        print(message)
        self.formatted.emit(message)

    def request_total_incomes(self):
        """Requests the total incomes from the file manager."""
        incomes = self.file_manager.get_all_incomes()
        return sum(incomes)

    # -----------  Communication Handling Methods -----------


    def receive_user_request(self, message):
        print()
        print(f"SOURCE -- {__name__}  method -- receive_user_request")
        print("----------------------------------------------------")
        print("received message:")

        try:
            target = message['target']
            package = message['request_package']
        except KeyError:
            logging.warning("lost track of command routing - key error ds")
            self.send_message("DataStream -- Sorry I lost track of the information. Try again, please.")
            self.finalize_update()
            return
        key = next(iter(package))
        data = package[key]
        if self.process_active:
            self.continue_operation(data)
            return
        if key == 'create_allocations' or key == 'create_spending_category':
            self.department = 'budgeting'
            self.budgeting_request.emit(package)
        else:
            print("final routing.......")
            self.request.emit(package)



    def receive(self, message : dict):
        """
        Receive and route command messages from the suer to system departments.
        Parameters
        ---------        
            message : dict
                dictionary  contatiing routing information and contextual data.
        Yields
        ------
            Emits signals to trigger department specific processes based on the intent of the message.
        """

        try:
            package = message["request_package"]
            target = message["target"]
            intent = message["intent"]
        except KeyError:
            logging.error(f"Sourse -- {__name__}  Routing Key Error")
            self.relay_system_message("data_stream", "I lost track of the conversation. Can you try repeating htat please?")

        if self.process_active:
            self.continue_operation(package['data'])
            return
        key = next(iter(package))
        if key == 'create_allocations' or key == 'create_spending_category':
            self.department = 'budgeting'
            self.budgeting_request.emit(package)
        else:
            print("final routing.......")
            self.request.emit(package)


    def receive_form_request(self, message):
        
        print(f"SOURCE --  {__name__}  mehtod receive_form_request")
        print(message)
        try:
            route_key = next(iter(message['routing']))
            routing = message['routing'][route_key]
        except KeyError:
            logging.error(f"Sourse -- {__name__}  Routing Key Error")
            self.relay_system_message("data_stream", "I lost track of the conversation. Can you try repeating htat please?")

        if routing['target'] == 'allocations' and routing['intent'] == 'create':
            self.department = 'budgeting'
            if not self.file_manager.file_cabinet.budget_folder['allocations']:
                self.data_flag = True
            self.budgeting_request.emit(message)
        else:
            print("final routing.......")
            self.request.emit({"request": routing["intent"], "data" :  message["data"]})



    def relay(self, message):
        """Direct messages to departments skipping the routing process. Used for follow up messages add presequences.
        Request signals accept any data type."""
        if self.active_department and self.active_department == 'budgeting':
            if message[0] in ["accept", "confirm", "inform"]:
                self.budgeting_follow_up.emit(message[1])
            else:
                self.budgeting_request.emit(message[1])
        elif self.active_department and self.active_department == 'accounting':
            if message[0] in ["accept", "confirm", "inform", "acknowledge"]:
                self.accounting_follow_up.emit(message[1])        
        elif self.active_department and self.active_department == 'system':
            self.system_request.emit(message[1])
      


    def system_information_request(self, department, response, follow_up = False, pre_sequence = False):
        """System inteaction request activates process state for follow ups and information gathering. """
        self.process_active = True
        self.active_department = department
        if self.comm:      
            self.comm.receive_system_message(response, follow_up = follow_up, pre_sequence=pre_sequence )




    def relay_system_message(self,department, message, follow_up = False, pre_sequence = False):
        """Direct relay of system messages o communicatios to skipp activating the process state. Used for follow up messages add presequences."""
        self.active_department = department
        if self.comm:
            self.comm.receive_system_message(message, follow_up = follow_up, pre_sequence = pre_sequence)




    def finalize_update(self, notification = None):
        """Finalizes operations and resets states to default setttings. Emits a notification if provided."""
        self.file_manager.update_ledger()
        self.restore_environment()
        self.update_system_data.emit(True)
            
        if notification:
            self.send_notification(notification)
        
    def restore_environment(self):
        self.context = None
        self.pending = None
        self.process_active = False
        self.active_department = None

        if self.comm:
            self.comm.turn = 'user'
            self.comm.floor_open = True
            self.comm.follow_up = False
            self.comm.environment_active = False


    def update_data(self):
        self.file_manager.update_display_data()
        QTimer.singlShot(1000, lambda: self.update_system_data.emit(True))
        # self.file_manager.update_display_data()
    


    def refresh_UI(self):
        self.update_system_data.emit(True)
    
    
    def fail_update(self, message = None):
        if message:
            self.send_notification(message)
        else:
            self.send_notification(f"Something went wrong with the entry.\nPlease try again....")

    
    def update(self, data):
        self.request.emit(data)


    def send_notification(self, text):
        self.notification.emit(text)


    def send_message(self, message):
        if self.comm:
            self.comm._listen(message)


    def retrieve_file_folders(self):
        return self.file_manager.file_cabinet.library
        

    def continue_operation(self, data: dict):
        # self.finalize.emit(data)
        pass



    def confirm(self, confirmed:str):
        if confirmed == 'positive':
            self.follow_up.emit(True)
        else:
            self.follow_up.emit(False)




    def post_message(self, message):
        if self.comm:
            self.comm.post_message(message)



    
    def display_message(self, message):
            self.page_display.emit(message)

    
    def retrieve_account_files(self):
        return self.file_manager.access_accounts()

    def retrieve_transaction_files(self):
        return self.file_manager.access_transactions()
    
    def retrieve_spending_categories(self):
        return self.file_manager.access_spending_accounts()
    
    def retrieve_allocated_expenses(self):
        return self.file_manager.access_allocations()
    
    def create_ledger_item(self, department, file, item,  secondary = None):
        match department:
            case "accounts":
                self.file_manager.update_accounts_file(file, item)
            case "transactions":
                self.file_manager.update_transactions_file(file, item, secondary)
            case "allocations":
                self.file_manager.update_transactions_file(file, item)
            case "spending":
                self.file_manager.update_budgeting_folder(file, item)
            case "system":
                self.file_manager.upddate_system_folder(file, item)
            case "user":
                self.file_manager.update_user_folder(file, item)

    def pass_data_structure(self, structure, information):
        print(f"received orders for data sharin:\nstructure -- {structure}\ninformation -- {str(information)}")
        self.update_activity.emit(structure, information)


    def retrieve_data_structure(self, structure, folder, section, field, fallback, secondary_field = None):
        if not structure:
            print(f"received orders for data retrieval:\nstructure -- {structure}")
            self.send_notification(f"Data structure retrieval failed. Unable to update display for {structure}")
            return
        
        print(f"received orders for data retrieval:\nstructure -- {structure}")
        return self.file_manager.build_data_structures(structure, folder, section, field, fallback, secondary = secondary_field)
    
    def retrieve_display_prep(self, display:str):
        if display == "overview":
            package = OVERVIEW_PACKAGE
            
            package['incomes'] = self.retrieve_data_structure([], "income", "income", "net_amount", 0.0)
            package['bills'] = self.retrieve_data_structure([], "expenses", "monthly_bills", "payment",  0.0)
            package['allocations'] = self.retrieve_data_structure([], "budget", "allocations", "spending_limit", 0.0)
            
            package['fixed_occurrences'] = len(package['incomes']) if package['incomes'] else 0
            package['variable_occurrences'] = len(package['allocations']) if package['allocations'] else 0

            occurrences = self.retrieve_data_structure([], "income", "income", "occurrences", {})

            projection_count = 0
            if occurrences:
                projections = []
                amounts = []
                for proj in occurrences:
                    projection_count += len(proj)
                    projections.append(len(proj))
                package['occurrences'] = projections
                package['count'] = projection_count
        return package

            
            