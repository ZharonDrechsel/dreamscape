import inspect
from PySide6.QtCore import QObject, Signal, QTimer
from datetime import datetime, date
from app.gui.components.communications import Communications
from app.gui.components.communications import StatementObjective
from app.data_manager import Data
from app.gui.ritualUI import language_library as lib
from app.gui.ritualUI.translator import Translator
import random
import sqlite3
from app.gestures import PulsingBeacon
import logging



logging.basicConfig(
    filename='dreamscape_system.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


class SystemIntelligence(QObject):
    
    current_date = datetime.now()
    archive_opened = Signal(bool)
    file_lock_changed = Signal(bool)
    validate_user = Signal(bool)
    user_status = None
    gesture = Signal(str)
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
        self.user = UserState() 
        
        self.communications = Communications(data_stream=self.data_stream)
        
        self.controller  =  None 
        self.file_lock = True  
        self.files_set = False
        self.new_user = True
        self.onboarding_complete = True
        self.checking_user_envionment = False
        
        self.communications.Speaker.connect(self.accept_incoming)
        
        self.discussion = {}
        self.discussion['follow_up'] = False
        self.discussion['pre_sequence'] = False  
        self.fluency = "no_proficiency"
        self.speaker = {}

    
    
    def connect_to_datastream(self, stream):
        self.data_stream = stream
        self.communications.data_stream = self.data_stream
        self.data_stream.update_system_data.connect(self.update_interface)
        self.data_stream.set_environment.connect(self.interpersnoalize)
        self.data_stream.system_request.connect(self.continue_discussion)


    def get_user_info(self, table, column, where_clause=None, params=(), file = r'C:\Users\zdrec\projects\fin_app\user.db'):
        """
        Retrieve a single value from an SQLite database.

        :param db_path: Path to the SQLite database file
        :param table: Table name
        :param column: Column name to retrieve
        :param where_clause: Optional WHERE condition (without 'WHERE')
        :param params: Tuple of parameters for the WHERE clause
        :return: The single value or None if not found
        """
        try:
            conn = sqlite3.connect(file)
            cursor = conn.cursor()

            # Build query
            query = f"SELECT {column} FROM {table}"
            if where_clause:
                query += f" WHERE {where_clause}"
            query += " LIMIT 1;"  # Ensure only one row is returned

            cursor.execute(query, params)
            result = cursor.fetchone()

            return result[0] if result else None

        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return None
        finally:
            conn.close()



    def _set_user_info(self, table, column, set_value, where_clause=None, params=(), file = r'C:\Users\zdrec\projects\fin_app\user.db'):
        """
        Retrieve a single value from an SQLite database.

        :param db_path: Path to the SQLite database file
        :param table: Table name
        :param column: Column name to retrieve
        :param where_clause: Optional WHERE condition (without 'WHERE')
        :param params: Tuple of parameters for the WHERE clause
        :return: The single value or None if not found
        """
        try:
            conn = sqlite3.connect(file)
            cursor = conn.cursor()

            # Build query
            query = f"UPDATE {column} SET {set_value}"
            if where_clause:
                query += f" WHERE {where_clause}"
            query += " LIMIT 1;"  # Ensure only one row is returned

            cursor.execute(query, params)

        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return None
        finally:
            conn.close()



    def lock_files(self):
        self.file_lock = True  # Lock all files at once

    def unlock_files(self):
        self.file_lock = False  # Unlock global access
    
    def mark_as_set(self):
        self.file_set = True

    def open_file_cabinet(self):
        self.archive_opened.emit(True)

    
    
    def update_interface(self):
        pages = ['living_room', 'library']
        if self.controller:
            try:
                for name in pages:
                    self.controller[name].skyline.set_header_content()
                self.controller['library'].accounts_file.refresh_accounts()
                self.controller['library'].display_transactions(is_open = True)
                self.controller['living_room'].activity.show_allocations
            except Exception as e:
                print("system update error -- ", e)
                logging.error(f"SOURCE  --  {__name__} Failed method update_interface")
        else:
            print("system malfunction")

    def set_system_gesture(self, room, level, target):
        if self.controller:
            self.controller[room].send_gesture(target, level)
            return

    def interpersnoalize(self):
        self.evaluate_user_state()
        self.evaluate_proficiency()
        # self.gesture.emit(self.user_status)

        # if self.new_user:
        # message = lib.new_start
        # html = lib.BASE_TEMPLATE.replace("CONTENT_PLACEHOLDER", message)

        # html = lib.BASE_TEMPLATE.format(content=message)
        self.data_stream.display_message("DreamScaape Finanical...Communications are open.")
        self.data_stream.pass_data_structure("user_information", self.user)
        
        # QTimer.singleShot(10000, lambda: self.set_system_gesture("living_room", "continuous", "response"))
        return

        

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
    


    def evaluate_user_state(self):
        today = date.today()
        primary = None
        onboarding = None

        accessed = self.get_user_info(table = "user_information", column = "initialize_date")
        user_name = self.get_user_info(table = "user_information", column="user_name")
        self.user.user_name = user_name

        if not accessed:
            self.new_user = True
            self.user.user_status = "restricited"
            self._set_user_info(table = "user_information", column = "iniitialize_date", set_value= "iniitialize_date = ?", params=(today, ))
        else:
            primary = self.get_user_info(table = "user_information", column="primary_account")
            onboarding = self.get_user_info(table = "user_information", column="onboarding_complete")
            self.user.primary_account = primary
            self.user.user_status = "user_access"
            self.evaluate_ledger()
        
        if not onboarding:
            self.onboarding_complete = False
            self.user.onboarding_complete = False
        elif onboarding and onboarding == 0:
            self.onboarding_complete = False
            self.user.onboarding_complete = False
        self.onboarding_complete = True
        self.user.onboarding_complete = True

        if primary and self.data_stream:
            self.data_stream.set_primary(primary)
        self._set_user_info(table = "user_information", column="last_open", set_value ="last_open = ?", params=(today, ))
    


    def evaluate_ledger(self):
        self.files = [("transactions", self.data_stream.file_manager.file_cabinet.transactions_folder['primary_transactions']),
                    ("income", self.data_stream.file_manager.file_cabinet.income_folder['income']),
                    ("expenses", self.data_stream.file_manager.file_cabinet.expenses_folder['expenses']),
                    ("spending_category", self.data_stream.file_manager.file_cabinet.budget_folder['spending_category'])
                    ]
        for file in self.files:
            self.user.set_user_state(file)


    def unlock_discussion(self, discussion):
        print("unlocking.........")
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
            logging.error("Unable to unlock discussion references", exc_info=True)
            refrerences = "locked"
        return context, refrerences


    def accept_incoming(self, semantics:dict):
        print()
        print(f"SOURCE -- {__name__}  method -- accept incoming")
        print("-------------------------------------------------")
        print("received message to translate.")
        
        social, references = self.unlock_discussion(semantics)
        print()
        print("Discussion")
        print("-----------")

        print(f"Context :        {social}")
        print()
        print(f"References :     {references}")
        
        if social == 'locked' and references == 'locked':
            logging.error("Unable to conintue discussion - 'locked'", exec_info = True )
            self.data_stream.relay_system_messsage("Sorry I lost track of the information and need to restart the process.")
            return
        elif social == 'locked' or references == 'locked':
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
        if 'type' in translation and translation['type'] is None:
            self.data_stream.relay_system_message('system', translation['message'])
            return
        if 'type' in translation and  translation['type'] == 'command':
            print("routing command.........")
            self.data_stream.receive_user_request(translation)
            return
        self.discussion.update(record)
        self.discussion['suggestion'] = record.get('suggestion')
        if record.get("target") == "intro" or self.discussion["suggestion"] == "suggest":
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

        status = self.user.status()
        status_check = self.user._get_status()
        message_parts = []
        for key, value in status.items():
            status = 'have' if value else 'have no'
            message_parts.append(f"You {status if status else 'have no'} {key}")
        
        extension = None
        
        if not status_check:
            extension = "Adding your starting balances is a good place to start if you have balances to enter."
        elif status_check in [(False, True, True, False)]:
            extension = "You can start adding some transactions to start tracking your spending, or create some spending categories."
        elif status_check in [(False, True, False, False)]:
            extension = "If you have any incomes to enter you can use the form or jsut use the comm to add a new one."
        
        message = f"\u2022{message_parts[0]}\n\u2022{message_parts[1]}\n\u2022{message_parts[2]}\n\u2022{message_parts[3]}\n\n{extension if extension else ""}"
        return message

    def sent_orientation_gesture(self):
        if self.new_user:
            self.gesture.emit("welcome_user")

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

                message = self._get_status_message()
                # self.retrieve_from_catalog('messaging',  f"{response}_{target}_{topic}", proficiency)
                self.data_stream.relay_system_message("system", message)

        

    def evaluate_proficiency(self):
        self.user.check_onboarding()
        status = self.user._get_status()
        match status:        
            case (False, False, False, False):
                self.discussion['fluency'] = 'no_proficiency'
                return 'no_proficiency'
            case (True, False, False, False) | (False, True, False, False) | (False, False, True, False) | (False, False, False, True):
                self.discussion['fluency'] = 'learning_proficiency'
                return 'learning_proficiency'
            case (True, True, False, False) | (True, False, True, False) | (True, False, False, True) | (False, False, True, True) | (False, True, False, True) | (False, True, True, False):
                self.discussion['fluency'] = 'developing_proficiency'
                return 'developing_proficiency'
            case (True, True, True, False) | (True, True, False, True) | (True, False, True, True) | (False, True, True, True):
                return 'established_proficiency'
            case (True, True, True, True):
                return 'fluent'
        
        return "no proficiency"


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
        self.user_name = None
        self.primary_account  = None
        self.proficiency = None
        self.user_opened = None
        self.has_transactions = False
        self.has_income = False
        self.has_bills = False
        self.has_allocations = False
        self.has_primary = False
        self.onboarding_complete = False
        self.user_status = None


    def __str__(self):
        return f"USER INFORMATION\n"\
              f"User Name: {self.user_name}\n"\
              f"Primary Account: {self.primary_account if self.primary_account else 'No primary account'}\n"\
              f"Environment Proficiency: {self.proficiency}\n"\
              f"Access date: {datetime.strftime(self.user_opened, "%d/%m/%Y, %H:%M:%S") if self.user_opened else datetime.strftime(datetime.today(), "%d/%m/%Y, %H:%M:%S")}\n"\
              f"Current status: {self.user_status}"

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
            case 'spending_cateogry':
                self.has_allocations = True if files else False

    def status(self):
        return { "transactions": self.has_transactions, "incomes": self.has_income,
                "fixed expenses": self.has_bills,"  spending_category": self.has_allocations}
    
    def _get_status(self):
        return ( self.has_transactions,  self.has_income,
                 self.has_bills, self.has_allocations)
    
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
        if self.has_primary:
            self.onboarding_complete = True
