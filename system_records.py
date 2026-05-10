import inspect
from PySide6.QtCore import QObject, Signal
from datetime import datetime, date
from app.gui.components.communications import Communications
from app.gui.components.communications import StatementObjective
from app.data_manager import Data
from app.gui.ritualUI import language_library as lib
from app.gui.ritualUI.translator import Translator
import random


import logging



logging.basicConfig(
    filename='dreamscape_system.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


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

    # social_roles = {"inquire": 'answer', 
    #                    "invite": 'accepte',
    #                    "ask": 'answer',
    #                    "inform": "acknowledge",
    #                    "request": 'accept',
    #                    }
    
    adjacency_pairs = {
                    "inquire"   : "answer",
                    "greet"     : "greet",
                    "offer"     : "accept", 
                    "complain"  : "acknowledge",
                    "invite"    : "accept",
                    "request"   : "accept",
                    "inform"    : "acknowledge",
                    "confrim"   : "acknowledge",
                    "ask"       : "answer"
                }


    def __init__(self):
        super().__init__()

        self.data_stream = None

        self.user = UserState()  # Initialize user state
        self.communications = Communications(data_stream=self.data_stream)
        # self.objectives = StatementObjective()
        
        
        self.controller  =  None 
        self.file_lock = True  
        self.files_set = False
        self.checking_user_envionment = False

        self.communications.directive.connect(self.set_directive)
        self.communications.Speaker.connect(self.accept_incoming)
        
        self.discussion = {}
        self.discussion['follow_up'] = False
        self.discussion['pre_sequence'] = False  
        self.fluency = "no_proficiency"
        self.speaker = {}

    def lock_files(self):
        self.file_lock = True  # Lock all files at once

    def unlock_files(self):
        self.file_lock = False  # Unlock global access
    
    def mark_as_set(self):
        self.file_set = True

    def open_file_cabinet(self):
        self.archive_opened.emit(True)

    def update_interface(self):
        if self.controller:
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
        self.data_stream.set_environment.connect(self.interpersnoalize)
        self.data_stream.system_request.connect(self.continue_discussion)



    def interpersnoalize(self):
        self.evaluate_user_state()
        self.evaluate_proficiency()
        if self.user and not self.user.user_opened:  
            self.user_status = 'new_user'  
            today = self.user.record_first_access()
            self.save_first_open(today)
            message = self.retrieve_from_catalog('messaging', 'greeting', 'intro')
            self.data_stream.relay_system_message('system', message)
            return
        else:
            self.welcome()
            


    def welcome(self):
        message = self.retrieve_from_catalog("acknowledgements", "greeting", "offer_greeting_acknowledgement")
        if self.data_stream:
            self.data_stream.relay_system_message("system", message)




    def retrieve_from_catalog(self, role:str, topic:str, suggestion:str):
        archive = lib.CONTEXT_MAP.get(role)
        if archive and topic in archive:
            check = random.choice(archive[topic][suggestion])
            print(check)
            return random.choice(archive[topic][suggestion])
        return None
    


    def set_directive(self, objective):
        match objective:
            case StatementObjective.COMMAND:
                pass ## currently handled in comm
            case StatementObjective.QUESTION:
                self.discussion['follow_up'] = True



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


    def unlock_discussion(self, discussion):
        print("unlocking.........")
        print(discussion)

        try:
            context_key = next(iter(discussion['context']))
            context = discussion['context'].get(context_key)
        except KeyError:
            logging.error("Unable to undlock discussion context", exc_info=True)
            context = "locked"
        
        try:
            reference_key = next(iter(discussion['routing']))
            refrerences = discussion['routing'].get(reference_key)
        except KeyError:
            logging.error("Unable to undlock discussion references", exc_info=True)
            refrerences = "locked"
        
        return context, refrerences


    # def select_response(self, intent: str, confirmed = True):
    #     if intent.lower() == 'greet':
    #         # self.greet()
    #         pass
    #     elif intent.lower() == None:
    #         Translator().encode_greeting()

    def accept_incoming(self, semantics:dict):
        print()
        print(f"SOURCE -- {__name__}  method -- accept incoming")
        print("-------------------------------------------------")
        print("received message to translate.")
        
        social, references = self.unlock_discussion(semantics)
        print()
        print("Discussion")
        print("-----------")
        
        context = semantics['data']
        print(f"Context :        {social}")
        print()
        print(f"References :     {references}")
        
        if social == 'locked' and references == 'locked':
            logging.error("Unable to conintue discussion - 'locked'", exec_info = True )
            self.data_stream.relay_system_messsage("Sorry I lost track of the information and need to restart the process.")
            return
        elif social == 'locked':
            logging.error("Unable to conintue discussion - 'locked'", exec_info = True )
            self.data_stream.relay_system_messsage("Sorry I lost track of the information and need to restart the process.")
            return
        
        self.discussion.update(social)
        status = self.evaluate_proficiency()
        social['fluency'] = status
        print(f"Status -- {status}")
        print("Attempting to suggest a respons.......")
        translation, record = Translator().translate(social, 
                                             references, 
                                             semantics['data']
                                             )
        
        print(translation)
        if 'type' in translation and  translation['type'] == 'command':
            print("routing command.........")
            self.data_stream.receive_user_request(translation)
            return
        self.discussion.update(record)
        self.discussion['suggestion'] = record.get('suggestion')
        if record.get("target") == "intro":
            self.discussion['follow_up'] = True
            self.discussion['pre_sequence'] = True
            self.checking_user_envionment = True


        self.data_stream.system_information_request('system', translation['message'], 
                                                    follow_up= self.discussion['follow_up'], 
                                                    pre_sequence = self.discussion['pre_sequence'])



    def identify_state(self):
        pass
        if self.user.user_opened:
            return True
        

    def assume_response(self, topic):
        match topic:
            case 'guidance':
                 return self.identify_state()



    def _get_status_message(self):
        status = None

        status = self.user._get_status()
        message_parts = []
        for key, value in status.items():
            status = 'have' if value else 'have no'
            message_parts.append(f"You {status if status else 'have no'} {key}")

        message = f"{message_parts[0]}\n{message_parts[1]}\n{message_parts[2]}\n{message_parts[3]}\n{message_parts[4]}"
        return message



    def continue_discussion(self, continuation: bool):
        print()
        print(f"Source -- {self}    method -- continue_discussion")
        print(f"Received a request to continue the discussion with the user: {continuation}")
        print(F"process checking state -- {self.checking_user_envionment}")
        if continuation:
            if self.checking_user_envionment:
                print("checking status - if user has transaction or onboarding complete")
                status = self.user.status()
                print(f"the status is {status}")
                self.checking_user_envionment = False
                proficiency = self.discussion['fluency']
                resume = self.discussion['current_topic'] if 'current_topic' in self.discussion else 'failed'
                if resume == 'failed':
                    self.data_stream.relay_system_message("system", "I lost track of our current conversation.")
                    return
                topic = self.discussion['topic'] if 'topic' in self.discussion else None
                response = self.discussion['response']
                target = self.discussion['target']
                message = self._get_status_message()
                self.retrieve_from_catalog('messaging',  f"{response}_{target}_{topic}", proficiency)
                self.data_stream.relay_system_message("system", message)

        

    def evaluate_proficiency(self):
        self.user.check_onboarding()
        status = (self.user.has_transactions, self.user.has_balances, self.user.has_income, 
               self.user.has_income, self.user.has_bills, self.user.has_allocations)
        
        len([i for i in status if i == False]) > 2
        match status:        
            case (False, False, False, False, False, False):
                self.discussion['fluency'] = 'no_proficiency'
                return 'no_proficiency'
            case (True, False, False, False, False, False):
                self.discussion['fluency'] = 'learning_proficiency'
                return 'learning_proficiency'
            case (True, True, False, False, False, False):
                self.discussion['fluency'] = 'developing_proficiency'
                return 'developing_proficiency'
            case (True, True, True, True, False, False):
                self.discussion['fluency'] = 'expanding_proficiency'
                return 'expanding_proficiency'
            case (True, True, True, True, True, False):
                self.discussion['fluency'] = "establishing_proficiency"
                return "establishing_proficiency"
            case (True, True, True, True, True, True):
                self.discussion['fluency'] = 'fluent'
                return 'fluent'

    def save_first_open(date:date, filename = r'C:\Users\zdrec\projects\fin_app\app\data\first_open_date.txt'):
        try:
            with open(filename, 'w') as file:
                    file.write(date.strftime('%Y-%m-%d'))
        except Exception as e:
            print(f"Error saving monthly update flag: {e}")
            logging.error("Could not save monthly update flag", exc_info=True)


    def load_first_open(filename = r'C:\Users\zdrec\projects\fin_app\app\data\first_open_date.txt'):
        try:
            with open(filename, 'r') as file:
                flag = file.read().strip()
                return datetime.strptime(flag, '%Y-%m-%d').date()
        except FileNotFoundError:
            print('file does not exist...')
            logging.error("File not found", exc_info=True)
            return None        
        




class UserState:
    def __init__(self):
        self.user_opened = None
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
            case 'balances':   
                self.has_balances = True if files else False
            case 'onboarding':
                self.onboarding_complete = True if files else False
                


    def status(self):
        return {"open_date": self.user_opened, "has_transactionss": self.has_transactions,
                "has_income": self.has_income, "has_allocations": self.has_allocations,
                "has_bills": self.has_bills, "onboarding": self.onboarding_complete}
    
    def _get_status(self):
        return {"transactions": self.has_transactions, "incomes": self.has_income,
                "expenses": self.has_income, "allocations": self.has_allocations,
                "has_bills": self.has_bills}
    
    def record_first_access(self):
        if not self.user_opened:
            self.user_opened = date.today()
            return self.user_opened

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

    def check_onboarding(self):
        if self.has_transactions and self.has_balances:
            self.onboarding_complete = True
