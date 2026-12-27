
from PySide6.QtCore import Signal
from ..gui.ritualUI.response_data import missing_data
from .. import semantics
from . import accounting_responses
from ..process_messages import PROCESS, PROCESS_MESSAGES  # type: ignore
from .. import process_messages
from ..gui.ritualUI.coordinator import Coordinator
from .budget_data import SpendingCategory
from .budget_data import Allocation
from .. import semantics as prep
import logging
import nltk
import sqlite3
from datetime import datetime, date
from ..gui import display_library as display
logging.basicConfig(
    filename='dreamscape_budgeting.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


# ── CONSTANTS ─────────────────────────────────────────────────────────────────

STANDARDS = {
    "weekly":     ['weekly', 'weeekly', 'weeklly', 'wekly', 'weekkly', 'weeklyy', 'week'],
    'monthly':    ['monthly', 'month', 'montly', 'monhly', 'monthlly', 'monthllyy', 'monthlyy', 'moth', 'monh'],
    'biweekly':   ['biweekly', 'bi-weekly', 'biweeekly', 'byweekly'],
    'bimonthly':  ['bimonthly', 'bi-monthly', 'bymonlyly', 'bimonth', 'bimontly', 'bi-monly'],
    'quarterly':  ['quarterly', 'quareerly', 'quaterly', 'qarterly', 'quarter', 'qarterly', 'qaurterly',
                   'qartur', 'uarter', 'aurterly', 'quarely', 'quarterllly', 'qaruterly'],
    'annually':   ['annually', 'annualy', 'yearly', 'yearlyy', 'yearrly', 'yarly', 'yealy',
                   'anually', 'anuallly', 'annuallly', 'annual', 'anuall', 'annal', 'year', 'yearr']
}

import random


# ── CLASS ─────────────────────────────────────────────────────────────────────

class Budgeting:
    response = Signal(str)

    STANDARDS = STANDARDS  # accessible as self.STANDARDS or Budgeting.STANDARDS
    _new_category_id = 0
    _new_allocation_id = 0
    # ── INITIALIZATION ────────────────────────────────────────────────────────

    def __init__(self, data_stream):
        self.data_stream = data_stream
        self.process = PROCESS
        self.end_of_process = False
        self.in_process = False
        self.budget_coordinator = Coordinator(process_messages)
        
        
        # self.allocations = self.data_stream.retrieve_allocations()
        # self.categories = self.data_stream.retrieve_spending_categories()
        # self.accounts = self.data_stream.retrieve_accounts()
        
        
        if self.data_stream:
            self.data_stream.budgeting_request.connect(self._dispatch)
            self.data_stream.budget_operations.connect(self._create_allocation)
            self.data_stream.budgeting_follow_up.connect(self.accept_reply)

    # ── ROUTING ───────────────────────────────────────────────────────────────

    def _dispatch(self, request_form):
        print()
        print(f"SOURCE -- {__name__} method -- _dispatch")
        try:
            request = next(iter(request_form))
        except Exception:
            print("An error occurrd getting the reqeust...")
            logging.debug(f"SOURCE -- {__name__} can't access request method -- dispatch")
            self.data_stream.relay_system_message("Sorry I lost the track of the request, try again please.")
            self.data_stream.finalize_update()
            return
        print(f"extracted key -- {request}")

        if request == 'create_allocations':
            self._create_allocation(request_form[request])
            return
        if request == "create_spending_category":
            print("executing category creation.......")
            self._create_spending_category(request_form[request])
        else:
            print("it should not be gettin ghere.....")
            return

    # def _route_message(self, message):
    #     if not self.in_process:
    #         self._create_allocations(message)
    #     else:
    #         self.quality_control(message)



    def _create_spending_category(self, update_data):
        print()
        print(f"Source: {self}  method: _create_spending_category")
        print("=========================================================================================")
        data = update_data
        cat_id = self._generate_category_id()
        category_name = self.evaluate_expression(data)
        category_name = category_name[0] if category_name else None
        context = data.get('context', [])
        today = date.today()

        print(f"evaluating category {cat_id if cat_id else 0}")
        print(f"extracted nouns -- {repr(category_name)}")
        # these should arrive pre-filled, float_value for limit
        spending_limit = prep.account_context(data, 'float_value', 0)
        frequency = prep.account_context(data, 'frequency', 0)
        necessity = prep.account_context(data, 'necessity', 0)
        
        
        if not frequency:
            for word in data.get('context', []):
                if word in ['weekly', 'monthly', 'biweekly', 'bimonthly', 'quarterly', 'yearly']:
                    frequency = word
        
        if not necessity:
            for word in data.get('context', []):
                if word in ['need', 'needed', 'necessity', 'must', 'want', 'desire']:
                    necessity = word
        
        accounts = self.data_stream.retrieve_account_files()
        account_name =  data.get('account_name', [None])[0]
        acc_id = None
        print(f"evaluating account name -- {repr(account_name)}")
        if not account_name or account_name == category_name:
            for acc in accounts:
                if acc.account_name in context:
                    account_name = acc.account_name
                    acc_id = acc.accoun_number


        missing = [k for k, v in {
            'category name': category_name,
            'spending limit': spending_limit,
            'frequency':      frequency,
            'account name':   account_name
        }.items() if not v]

        if missing:
            self.retrieve_missing_fields(update_data, missing)


        new_category = {
            'category':      category_name,
            'spending_limit': spending_limit,
            'frequency':      frequency,
            'spending_total': 0,
            'account_name':   account_name
        }
        
        new_category = SpendingCategory(
            category_id= cat_id,
            category= category_name,
            spending_limit = spending_limit,
            spending_total = 0,
            frequency=frequency,
            necessity=necessity,
            account_routing=account_name,
            creation_date=today,
            routing_id=acc_id,
            parent_id=0

        )

        self.data_stream.create_ledger_item("budgeting", new_category)
        self.data_stream.finalize_update(notification=f"New spending category '{category_name}' has been added.")



    def retrieve_missing_fields(self, update_data, missing_data):
        # if self.budget_coordinator._tcu < 3:
                self.budget_coordinator.configure(
                    job='create_spending_category',
                    pending_action=self.resume,
                    reference_files=update_data,
                    process_log=self.process['create_fields']
                )
                self.data_stream.relay_system_message('budgeting', f"Please provide the following: {', '.join(missing_data)}", follow_up=True)
                return
        # else:
        #     self.data_stream.display_message('budgeting', "Sorry, I wasn't able to get the required information. Please try again.", follow_up=False)
        # self.data_stream.finalize_update()
        # return


    def _create_allocation(self, update_data, category_id=None):
        print(f"Source: {self}  method: _create_allocation")
        if not self.categoreis:
            self.categoreis = []
        cat_id = None
        data = update_data
        allo_id = self._generate_allocation_id()
        # extract nouns — first is allocation name, last may be account override
        nouns = self.evaluate_expression(data)
        
        category_account = None
        allocated_account = None
        
        context = data.get('context', [])
        
        for cat in self.categoreis:
            if cat.category in nouns:
                category_account = cat.category
                cat_id = cat.category_id

        if len(nouns) > 1:
            for name in nouns:
                allocated_account = name if name  != category_account else nouns[0]
                break

            if not allocated_account or not category_account:
                if len(context) > 2 and context[0] == 'create' and context[1] == 'allocations':
                    allocated_account = nouns[0]
                    category_account = nouns[1]
                    for c in self.categoreis:
                        if c == category_account:
                            cat_id = c.category_id
        

        if category_account and not cat_id:
            for c in self.categories:
                if c == category_account:
                    cat_id = c.category_id

        
        allocated_account = nouns[0] if nouns and not allocated_account else None

        spending_limit = prep.account_context(data, 'float_value', 0)
        frequency = prep.account_context(data, 'frequency', 0)
        necessity = prep.account_context(data, 'necessity', 0)


        if not frequency:
            for word in data.get('context', []):
                if word in ['weekly', 'monthly', 'biweekly', 'bimonthly', 'quarterly', 'yearly']:
                    frequency = word
        
        if not necessity:
            for word in data.get('context', []):
                if word in ['need', 'needed', 'necessity', 'must', 'want', 'desire']:
                    necessity = word

        account_name =  data.get('account_name', [None])[0]
        acc_id = None
        if not account_name or account_name == allocated_account or account_name == category_account:
            for acc in self.accounts:
                if acc.account_name in context:
                    account_name = acc.account_name
                    acc_id = acc.accoun_number

        

        missing = [k for k, v in {
            'allocation name': allocated_account,
            'spending limit':  spending_limit,
            'frequency':       frequency,
            'necessity':       necessity,
            'category':        category_id
        }.items() if not v]

        if missing:
            self.retrieve_missing_fields(update_data, missing),

        
        new_allocation = Allocation(
            allocation_id=allo_id,
            name = allocated_account,
            spending_limit=spending_limit,
            spending_total = 0,
            frequency=frequency,
            necessity=necessity,
            account_routing = account_name,
            category_id = cat_id,
            routing_id = acc_id
        )

        self.data_stream.file_manager.create_ledger_item("buddgeting", new_allocation)
        self.data_stream.finalize_update(notification=f"New allocation '{allocated_account}' has been added.")

    def continue_process(self, response):
        print("Conitinuing the update process.....")
        if not self.budget_coordinator.processing:
            print("This is the first step")
            self.budget_coordinator.update_process()
            print(f"turn construction unit:   {self.budget_coordinator._tcu}")
        print(f"current step:   {self.budget_coordinator.processing}")

        step = self.budget_coordinator.processing
        self.budget_coordinator.message_log = step['context']
        message = accounting_responses.get_message_context(self.budget_coordinator.message_log)
        self.data_stream.relay_system_message("budgeting", message)

    def resume(self, message):
        parts = nltk.tokenize.word_tokenize(message)
        if self.budget_coordinator.job == 'create_fields':
            print("resuming process for creating fields.....")
            if self.budget_coordinator.reference_files:
                self.budget_coordinator.reference_files['context'] = parts
                self.budget_coordinator.update_process()
            self._create_allocations(self.budget_coordinator.reference_files)
            return


    def confirm_follow_up(self, message:str):
        if self.budget_coordinator.process == "confirm_spending_cateory":
            parts = []
            start = 0

            for index, char in enumerate(message):
                if char == ' ':
                    word = message[start:index]
                    parts.append(word)
                    start = index + 1
            if start < len(message):
                parts.append(message[start:])
                
            data = self.budget_coordinator.pending_data
            references = self.budget_coordinator.reference_files
            if 'category' in references:
                data['category']['category'] = references['category']



    def accept_reply(self, message):
        if not message:
            print("SOMETHING WENT TERRIBLY WRONG!")
            return
        reference = self.budget_coordinator.reference_files
        if self.budget_coordinator._tcu == (self.budget_coordinator.end_of_process):
            self.end_of_process = True
        else:
            self.budget_coordinator.update_process()

        self.budget_coordinator.reference_files[reference].append(message)
        if self.end_of_process:
            self.end_of_process = False
            self.data_stream.data_flag = False
            self._create_allocations(self.budget_coordinator.reference_files)
            return
        self.continue_process(message)

    def reqeust_follow_up(self, context, continue_interaction=False):
        next_question = None
        if 'follow_up' in context:
            next_question = context['follow_up'] if 'follow_up' in context else None
        if not next_question:
            self.data_stream.send_notification("Something got lost in translation. Sorry for the inconvenience")
            return
        message = accounting_responses.get_message_context(next_question)
        if message:
            self.data_stream.system_information_request("budgeting", message, follow_up=continue_interaction)

    # ── VALIDATION & UTILITIES ────────────────────────────────────────────────

    def check_entry_values(self, data):
        failed = False
        folders = []
        name = semantics.account_context(files=data, folder='name', index=0)
        freq = semantics.account_context(files=data, folder='frequency', index=0)
        if not name or not freq:
            failed = True
        if not name:
            folders.append('name')
        if not freq:
            folders.append('frequency')
        return failed, folders

    def update_fields(self, first_package, second_packag):
        if 'context' in first_package:
            for term in first_package:
                if term in ['weekly', 'monthy', 'bi-weekly', 'monthly']:
                    if 'frequency' in second_packag:
                        second_packag['frequency'].append(term)

    def find_values(self, file: str, data: dict, context):
        field = file
        match field:
            case 'name':
                if 'account_name' in data and data['account_name']:
                    return data['account_name'][0]
                value = self.evaluate_expression(data)
                return value
            case 'float_value':
                value = prep.float_context(data['context'])
                return value
            case 'frequency':
                if 'recurrence' in data and data['recurrence']:
                    return data['recurrence'][0]
                for i, (word, pos) in enumerate(context.items()):
                    for k, v in self.STANDARDS.items():
                        if str(word) in v:
                            return k
                        elif str(word) in ['every', 'each'] and i + 1 < len(context) and context[i + 1][0] in v:
                            return k
                return None
            case 'necessity':
                for pair in data['expressions']:
                    if pair[0] in ['need', 'necessity', 'must', 'needed']:
                        return 'need'
                    elif pair[0] in ['want', 'desire', 'optional', 'wanted', 'wants']:
                        return 'want'
                return None


    def _generate_category_id(self, db_path = r'C:\Users\zdrec\projects\fin_app\app\accounting\'budget.db'):
        """
        Retreive the last transaction id number from the databas and 
        return the next value. 

        Returns
        ------
        next_transaction_number : int
            The next available transaction number (last recorded number + 1) 
        """

        conn = sqlite3.connect(db_path)
        c = conn.cursor()
        try:
            c.execute("SELECT MAX(category_id) FROM spending_category")
            result = c.fetchone()
            last_number = result[0] if result and result[0] is not None else 0
        except Exception as e:
            logging.info("something happened")
            print(f"Failed to fetch transaction number: {e}")
            last_number = 0
            
        self._new_category_id = last_number + 1 if last_number else 1


    def _generate_allocation_id(self, db_path = r'C:\Users\zdrec\projects\fin_app\app\accounting\budget.db'):
        """
        Retreive the last transaction id number from the databas and 
        return the next value. 

        Returns
        ------
        next_transaction_number : int
            The next available transaction number (last recorded number + 1) 
        """

        conn = sqlite3.connect(db_path)
        c = conn.cursor()
        try:
            c.execute("SELECT MAX(allocation_id) FROM allocations")
            result = c.fetchone()
            last_number = result[0] if result and result[0] is not None else 0
        except Exception as e:
            logging.info("something happened")
            print(f"Failed to fetch transaction number: {e}")
            last_number = 0
            
        self._new_allocation_id = last_number + 1


    def evaluate_expression(self, data: dict):
        nouns = []
        expressions = data['expressions']

        for i, (word, tag) in enumerate(expressions):

            # Case 1: "allocation for gas"
            if word == 'allocations' and i > 0:
                prev_word, prev_tag = expressions[i - 1]
                if prev_tag == 'NN':
                    nouns.append(prev_word.lower())

            # Case 2: "for gas" or "for snacks"
            elif word == 'for' and i + 1 < len(expressions):
                next_word, next_tag = expressions[i + 1]
                if next_tag in ['NN', 'NNS'] and next_word not in ['a', 'an', 'you', 'us', 'them', 'our', 'the']:
                    nouns.append(next_word.lower())
                elif i + 2 < len(expressions):
                    # fallback if next word is filler
                    fallback_word, fallback_tag = expressions[i + 2]
                    if fallback_tag in ['NN', 'NNS']:
                        nouns.append(fallback_word.lower())

            # Case 3: plural nouns "tickets", "snacks", "groceries"
            elif tag == 'NNS':
                nouns.append(word.lower())

        return nouns


    def get_overview(self, incomes, bills, allocations):
        overview_data = display.update_overview(incomes, bills, allocations)
        return overview_data