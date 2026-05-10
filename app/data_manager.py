
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Signal
from .gui.components.communications import Communications
from .response import Response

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
    
    # ----- Operation Flow Signals ------
    
    resume = Signal()           # unoperationlal I think, need to check
    confirmation = Signal(bool)  # Emits a boolean confirmation for modal quesitons
    follow_up = Signal(bool)     # Emits a follow up signal, might be obsolete, or may become the new method of follow -ups
    finalize = Signal(tuple)     # emits a tupole to finalize an operation - needs work.

    # I need to figure out what these are for. 

    response = Signal(str)
    reprocess = Signal(dict)
    user_preference = Signal(object)
    request = Signal(dict)
    new_entry = Signal(dict)
    set_environment = Signal(bool)
    
    #  ---- State Management Attributes ----

    resolved = True         # Flag for resolved state of an operation
    process_active = False  # Flag for active processes. When true, messages will be routed to the active department until the process is finalized.
    interaction = None      # Stores the current interaction context for ongoing processes
    data_flag = False       # Flag for data related operations that require follow up information
    department = None       # Stores the current active department for routing messages
    initialized = False     # Flag for data stream initialization state

    articulate = Signal(bool)
    
    
    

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
        print("initializing the data stream........")
        self.active.emit(True)
        self.initialized = True
        print(f"data stream initialized -- {self.initialized}")




    def open_communications(self, comm):
        print("communications exists in the data ledger.............")
        self.comm = comm
        comm.confirm.connect(self.confirm)
        comm.communicate.connect(self.receive)
        comm.display_content.connect(self.display_message)




    def update_environment(self):
        if self.initialized:
            self.set_environment.emit(True)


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
        print(message)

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
        print(f"data --   {data}")
        if self.process_active:
            self.continue_operation(data)
            return
        
        if key == 'create_allocations':
            self.department = 'budgeting'
            if not self.file_manager.file_cabinet.budget_folder['allocations']:
                self.data_flag = True
                self.new_entry.emit(package)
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
            route_key = next(iter(message['routing']))
            routing = message['routing'][route_key]
            social_key = next(iter(message['context']))
            context = message['context'][social_key]
        except KeyError:
            logging.error(f"Sourse -- {__name__}  Routing Key Error")
            self.relay_system_message("data_stream", "I lost track of the conversation. Can you try repeating htat please?")

        if self.process_active:
            self.continue_operation(message['data'])
            return

        if routing['target'] == 'allocations' and routing['command'] == 'create':
            self.department = 'budgeting'
            if not self.file_manager.file_cabinet.budget_folder['allocations']:
                self.data_flag = True
            self.new_entry.emit(message)
        else:
            print("final routing.......")
            self.request.emit(message)


    def receive_form_request(self, message):
        
        print(f"SOURCE --  {__name__}  mehtod receive_form_request")
        print(message)
        try:
            route_key = next(iter(message['routing']))
            routing = message['routing'][route_key]
        except KeyError:
            logging.error(f"Sourse -- {__name__}  Routing Key Error")
            self.relay_system_message("data_stream", "I lost track of the conversation. Can you try repeating htat please?")

        if routing['target'] == 'allocations' and routing['role'] == 'create':
            self.department = 'budgeting'
            if not self.file_manager.file_cabinet.budget_folder['allocations']:
                self.data_flag = True
            self.new_entry.emit(message)
        else:
            print("final routing.......")
            self.request.emit({"request": routing["intent"], "data" :  message["data"]})



    def relay(self, message):
        """Direct messages to departments skipping the routing process. Used for follow up messages add presequences.
        Request signals accept any data type."""
        print()
        print(f"Source -- {self}  method -- relay")
        print(f"received message to realay for department {self.active_department}: {message}")
        if self.active_department and self.active_department == 'budgeting':
            self.budgeting_request.emit(message)
        elif self.active_department and self.active_department == 'accountig':
            self.accounting_request.emit(message)
        elif self.active_department and self.active_department == 'system':
            self.system_request.emit(message)




    def system_information_request(self, department, response, follow_up = False, pre_sequence = False):
        """System inteaction request activates process state for follow ups and information gathering. """
        self.process_active = True
        self.active_department = department
        if self.comm:      
            self.comm.receive_system_message(response, follow_up = follow_up, pre_sequence=pre_sequence )




    def relay_system_message(self,department, message, follow_up = False, pre_sequence = False):
        """Direct relay of system messages o communicatios to skipp activating the process state. Used for follow up messages add presequences."""
        self.department = department
        print(f"Source -- {self} method -- relay_system_message")
        print(f"received system message for {self.department} department: {message}")
        if self.comm:
            self.comm.receive_system_message(message, follow_up = follow_up, pre_sequence = pre_sequence)




    def finalize_update(self, notification = None):
        """Finalizes operations and resets states to default setttings. Emits a notification if provided."""
        print()
        print('finalizing the user request process.....')
        print(f"notificaiton:  {notification}")
        self.file_manager.update_ledger()
        self.update_system_data.emit(True)
        self.context = None
        self.pending = None
        self.process_active = False
        self.active_department = None

        if self.comm:
            self.comm.turn = 'user'
            self.comm.floor_open = True
            self.comm.follow_up = False
            self.comm.environment_active = False
            
        if notification:
            self.send_notification(notification)
        



    def update_data(self):
        self.update_system_data.emit(True)
        self.send_notification(f"The amount is an incorrect format")



        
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
            self.comm.process_query(message)




    def continue_operation(self, data: dict):
        self.finalize.emit(data)




    def confirm(self, confirmed:bool):
        self.follow_up.emit(confirmed)




    def post_message(self, message):
        if self.comm:
            self.comm.post_message(message)



    
    def display_message(self, message):
            self.page_display.emit(message)

 
    # def test(self, data):
    #     task = '#'
    #     pattern = fr'^re.escape(task)*\w*'
    #     role = pattern.match(pattern, data)


    # import re
    # def query_activity(self):
    #     self.file_manager.get_activity()


