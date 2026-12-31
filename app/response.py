# -*- coding: utf-8 -*-
"""
Created on Sun Nov 16 22:41:47 2025

@author: zdrec
"""

from PySide6.QtCore import QObject, Signal
single_numeric_target = ['balance', 'amount', 'total']
single_numeric_recepient = ['account', 'accounts']
multiple_field = ['bill', 'bills', 'income', 'incomes', 'transaction', 'transactions', 'allocation', 'allocations', 'goal']
DATA_SHAPES = {
    "numeric": {
        "targets": ["balance", "amount", "total"],
        "recipients": ["account", "accounts"]
    },
    "non_numerice": {"targets": ['name', 'date', 'type', 'class', 'classification', 'description', 'account', 'title']
                     },
    "multi": {
        "recipients": ["bill", "bills", "income", "incomes",
                       "transaction", "transactions",
                       "allocation", "allocations", "goal"]
    }
}

class Response(QObject):

    response_state = None
    respond = Signal()

    def __init__(self, response: str, context = None, preferred = False, follow_up = False):
        super().__init__()
        
        self.response_message = response # the message string
        self.context = context  # referrs to stored string that represents the subject matter, 
        self.preferred = preferred  # preferred response true or false
        self.turn_construction_unit = None

        self.objective = None   
        self.follow_up = follow_up
        self.modal = False # if the resonse message is modal, i.e yes/no
        self.receiver = None
        
       
    def __str__(self):
        return f"self.incoming_message : {self.response_message},\n"\
        f"message type:  {type(self.response_message)}\n\n"


class SystemResponse(Response):
    def __init__(self, speaker: str, response: str, context = None, reference = None, preferred = False, follow_up = False, pre_sequence = None):
        super().__init__(response, context, preferred, follow_up)
        self.speaker = speaker
        self.response_message = response
        self.context = context
        self.preferred = preferred
        self.follow_up = follow_up
        self.reference_file = reference
        self.pre_sequence = pre_sequence
        
        self.initiial_message = None 
        self.response_interaction = None  # the interatio instance that contains syntax 
        self.modal = False # if the resonse message is modal, i.e yes/no
        self.context_message = None
        
        self.turn_construction_unit = None
        
        self.objective = None # synax outcom for the objectve, i.e. command, question.









class HumanResources(QObject):
    def __init__(self, department_request, data_stream, interaction, response: object = None):
        super().__init__()
        self.department_request = department_request  # the sent out data request
        self.procedures = Procedure()
        self.data_stream = data_stream
        self.acccounting_resources = None
        self.request_type = None
        self.interaction = interaction
        self.response = response
        self.action_type = None
        self.data_stream.confirmation.connect(self.confirm_question)
        self.data_stream.resolve.connect(self.finalize)

    def process_accounting_contetn(self):
        if not self.reqeuest_type:
            return

        if self.reques_type == 'deposit_type_check':
            self.process_missing_deposit_type()
    def confirm_question(self, confirmed: bool):
        if confirmed:
            confirm_process = self.department_request['confirmation']['yes']
            action_message = self.acccounting_resources[confirm_process]
            # if self.action_type is Procedure.SYSTEMREQUEST:
            self.data_stream.request_information({"message": action_message, 'context': confirm_process,
                                                "placeholder": self.department_request['placeholder'],
                                                'slot': self.department_request['slot']})


        {"context": "confirm_income_deposit", 'placeholder': 'account_name', 'source': 'a function',
         'confirimation': {'yes': 'request_income_account', 'no': 'set_no_income'}}


    def finalize(self, message: dict):
        if message[self.department_request['placeholder']]:
            try:
                check = message[self.department_request['placeholder']][0]
            except IndentationError:
                check = None
        if check:
            if check not in self.department_request['data'][self.department_request['placeholder']]:
                self.department_request['data'][self.department_request['placeholder']].append(check)
                resume = self.department_request['slot']
                resume(self.department_request['data'])
        else:
            return
                


from enum import Enum

class Procedure(Enum):
        SYSTEMREQUEST = 0
        SYSTEMUPDATE = 1


CONFIRMATIONS ={"accounting": { 'confirm_income': {'actions': {'confirm': 'get_account_name', 'deny': 'deposit_cash'}, 'key': 'missing_income_account'},
                 'confirm_transaction': {'actions': {'confirm': 'process_transaction', 'deny': 'verify_cancellation'}, 'key': 'transaction_created'},
                 'confirm_balance': {'confirm': 'update_balances', 'deny': 'verify_balance_update'}, 'key': 'check_balances',
                 'edit_confirmation': {'confirm': 'revise', 'deny': 'cancel'}}}

MISSING_DATA = {
    "missing_account_name":         ["Can you please provide an account name so I can proceed?",
                                    "What is the account name?",
                                    "I need an account name in order to process the request"],

    "missing_transaction_type":     ["What type of transaction is this?",
                                    "Can you please provide the type of transaction, i.e purchase, deosit, etc",
                                    "I can't create a transaction without a transaction type, can you please enter it now?"],
    "missing_income_account":       ["Can you provide the income type, i.e salary, tax refunds, etc?",
                                     "What type of inncome is this?"],
    
    "missing_amount":               ["I didn't find an amount can you provide that for me please.",
                                     "What is the amount?",
                                     "The amount is missing, what is the total amount?"]
}




CONFIRM_PROCESS = {"confirm_income_deposit": ["Is this going to be an income deposit?", "Are you making an income deposit or straight cash?"]}
PROCESS_MAP = { 'confirm_process': CONFIRM_PROCESS }


class BusinessRules:

    confirmations = CONFIRMATIONS
    missing_data_requests = MISSING_DATA
    confirm_process = CONFIRM_PROCESS
    process_map = PROCESS_MAP

    def __init__(self, data:dict, reference_file:str, pending_process = None):
           self.data = data
           self.reference_file = reference_file
           self.pending_process = pending_process


    def retrieve_information(self, message, quantity = 1, access_key = None):
        folder = self.data[self.reference_file]

        try:
            name = message[self.reference_file][0]
        except IndexError:
            name = None

        if folder and name not in folder:
            folder.append(name)

        else:
            return
        

        


CONFIRMATIONS ={"accounting": { 'confirm_income': {'actions': {'confirm': 'get_account_name', 'deny': 'deposit_cash'}, 'key': 'missing_income_account'},
                 'confirm_transaction': {'actions': {'confirm': 'process_transaction', 'deny': 'verify_cancellation'}, 'key': 'transaction_created'},
                 'confirm_balance': {'confirm': 'update_balances', 'deny': 'verify_balance_update'}, 'key': 'check_balances',
                 'edit_confirmation': {'confirm': 'revise', 'deny': 'cancel'}
                }}

request = {'missing_data', 'additional_information', 'context'}


MISSING_DATA = {
    "missing_account_name":         ["Can you please provide an account name so I can proceed?",
                                    "What is the account name?",
                                    "I need an account name in order to process the request"],

    "missing_transaction_type":     ["What type of transaction is this?",
                                    "Can you please provide the type of transaction, i.e purchase, deosit, etc",
                                    "I can't create a transaction without a transaction type, can you please enter it now?"],
    "missing_income_account":       ["Can you provide the income type, i.e salary, tax refunds, etc?",
                                     "What type of inncome is this?"],
    
    "missing_amount":               ["I didn't find an amount can you provide that for me please.",
                                     "What is the amount?",
                                     "The amount is missing, what is the total amount?"]
}




CONFIRM_PROCESS = {"confirm_income_deposit": ["Is this going to be an income deposit?", "Are you making an income deposit or straight cash?"]}
PROCESS_MAP = { 'confirm_process': CONFIRM_PROCESS }