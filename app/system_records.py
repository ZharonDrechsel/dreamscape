import inspect
from PySide6.QtCore import QObject, Signal
from datetime import datetime
from app.gui.components.communications import Communications
from app.gui.components.communications import StatementObjective
from app.data_manager import Data
from app.gui.ritualUI import language_library as lib

class SystemIntelligence(QObject):
    
    current_date = datetime.now()
    archive_opened = Signal(bool)
    file_lock_changed = Signal(bool)
    validate_user = Signal(bool)
    user_status = None
    '''
        SystemRecords class stores all files centrally and accessed through the program.  
        Saves and lods files to and from the database.
        It is used to manage the financial records of the system.
        
    '''
    
    def __init__(self):
        super().__init__()

        self.data_stream = None

        self.user = UserState()  # Initialize user state
        self.communications = Communications(data_stream=self.data_stream)
        # self.objectives = StatementObjective()
        
        
        self.controller  =  None 
        self.file_lock = True  
        self.files_set = False

        self.communications.directive.connect(self.set_directive)
        self.communications.Speaker.connect(self.select_response)
        
        self.discussion = {}   

    def lock_files(self):
        self.file_lock = True  # Lock all files at once

    def unlock_files(self):
        self.file_lock = False  # Unlock global access
    
    def mark_as_set(self):
        self.file_set = True

    def open_file_cabinet(self):
        self.archive_opened.emit(True)

    def update_interface(self):
        print(f" Source:  {self}      method:  update_interface  ")
        print("A new transaction has been recoreded")

        if self.controller:
            print("The controller is accessable - updating display data for transactions........")
            pages = ['living_room', 'office', 'library']
            for name in pages:
                self.controller[name].skyline.set_header_content()
            self.controller['office'].accounts_file.refresh_accounts()
            self.controller['library'].display_transactions(is_open = True)
            self.controller['living_room'].activity.show_allocations

    def connect_to_datastream(self, stream):
        self.data_stream = stream
        self.communications.data_stream = self.data_stream
        self.data_stream.update_system_data.connect(self.update_interface)
        self.data_stream.set_environment.connect(self.is_new_user)
    
    def is_new_user(self, initializing=False):
        if initializing:
            self.evaluate_user_state()
        print(f" Source:  {self}      method:  is_new_user  ")
        print(f"Checking if user is new........")
        if not self.user.first_open_date:
            print("No first open date found - marking user as new and recording first access date........")
            self.user_status = 'new_user'
            print(f"user status:  {self.user_status}")
            print("recording first access date........")
            self.user.record_first_access()
            print(f"first open date:  {self.user.first_open_date}")
        if self.user_status == 'new_user':
            print("Attemting new user message display........")
            message =  "Looks like you're just getting started. If you're ever unsure what to do or need assistance finding anything, you can just ask for help and I'll do my best to guide you.\n\nAs we get to know each other it'll become easier for me to understand what you need. The more you interact, the more I learn!"
            # response = SystemResponse(response=message, preferred=True, follow_up=True, pre_sequence=True, reference=self.discussion['subject'])
            if self.data_stream:
                self.data_stream.display_message(message)

        # days = (datetime.now() - self.user.first_open_date).days
        # return days < 14-
    def set_directive(self, objective):
        if objective is StatementObjective.COMMAND:
                pass
        else:
            self.communications.interpret_meaning()



    def needs_transaction_guidance(self):
        return self.is_new_user() and not self.user.has_transactions
    


    def evaluate_user_state(self):
        self.files = [("transactions", self.data_stream.file_manager.file_cabinet.transactions_folder['primary_transactions']),
                      ("income", self.data_stream.file_manager.file_cabinet.income_folder['income']),
                      ("expenses", self.data_stream.file_manager.file_cabinet.expenses_folder['expenses']),
                      ("allocations", self.data_stream.file_manager.file_cabinet.budget_folder['allocations']),
                      ]

        for file in self.files:
            self.user.set_user_state(file)

    def select_response(self, semantics):
        
        self.discussion.update(semantics)
        # self.assume_response(semantics['subject'])
        act=semantics[1]['social_act']
        self.discussion['subject'] = semantics[1]['topic']
        self.discussion['reference'] = semantics[1]['suggestion']
        topic = semantics[1]['topic']
        suggested = semantics[1]['suggestion']
        status = (self.user_status, topic)
        match status:
            case ('new_user', 'orientation'):
                self.discussion['content'] = 'intro'

        t = Translator()
        message = t.retrieve_from_catalog(act, self.discussion['subject'], self.discussion['content'])

        print(message)
        self.communications.post_message(message)

    def identify_state(self):
        pass
        if self.user.first_open_date:
            return True
        

    def assume_response(self, topic):
        match topic:
            case 'guidance':
                 return self.identify_state()



class UserState:
    def __init__(self):
        self.first_open_date = None
        self.interaction_count = 0
        self.has_transactions = False
        self.has_income = False
        self.has_bills = False
        self.has_allocations = False
        self.has_balances = False
        self.onboarding_complete = False

    def set_user_state(self, logs):
        name = logs[0]
        files = logs[1]

        match name:
            case 'transactions':
                self.has_transactions = True if files else False
            case 'income':
                self.has_income = True if files else False
            case 'expenses':
                self.has_bills = True if files else False
            case 'allocations':
                self.has_allocations = True if files else False


    def status(self):
        return {"open_date": self.first_open_date, "has_transactionss": self.has_transactions,
                "has_income": self.has_income, "has_allocations": self.has_allocations,
                "has_bills": self.has_bills, "onboarding": self.onboarding_complete}

    def record_first_access(self):
        if not self.first_open_date:
            self.first_open_date = datetime.now()

    def increment_interaction(self):
        self.interaction_count += 1

    def complete_onboarding(self):
        self.onboarding_complete = False

    def record_transaction(self):
        self.has_transactions = False

    def record_income(self):
        self.has_income = False
    
    def record_bill(self):
        self.has_bills = False

    def record_allocation(self):
        self.has_allocations = False

    def record_balance(self):
        self.has_balances = False

