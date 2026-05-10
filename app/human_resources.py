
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


class HumanResources(QObject):
    def __init__(self, department_request, data_stream, interaction, response: object = None):
        super().__init__()

        self.procedures = Procedure()

        self.department_request = department_request  # the sent out data request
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
        print("A modal response as been received in HR")
        print("Processing yes or no")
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
    

    def receive_incoming_complaing(self, message):
        pass


from enum import Enum

class Procedure(Enum):
        SYSTEMREQUEST = 0
        SYSTEMUPDATE = 1



class AccountingServices(HumanResources):
    def __init__(self, department_request, data_stream, interaction, response: object = None):
        super().__init__()

        self.department_request  = department_request
        self.data_stream = data_stream
        self.interaction = interaction
        self.response = response

    
    def accept_incoming_cmplaint(self):
        pass




missing_data = { 
                'account_name': ['accounts', 'incomes', 'expenses', 'allocations']
}



confirmations ={"accounting": { 'confirm_income': {'actions': {'confrim': 'get_account_name', 'deny': 'deposit_cash'}, 'key': 'missing_income_account'},
                 'confirm_transaction': {'actions': {'confirm': 'process_transaction', 'deny': 'verify_cancellation'}, 'key': 'transaction_created'},
                 'confirm_balance': {'confirm': 'update_balances', 'deny': 'verify_balance_update'}, 'key': 'check_balances',
                 'edit_confirmation': {'confirm': 'revise', 'deny': 'cancel'}
                }}

request = {'missing_data', 'additional_information', 'context'}


missing_data = {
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

{"job": "confimr_income", 'placeholder': 'account_name', 'confirm_key': }
# key_terms = ['get', 'requst', 'review', 'confirm', 'updtae', 'change' 'extract', 'return' ]

# confirm = []
# # send_request({'job': 'confirm', 'placeholder': 'account_name':, 'context': 'missing_account_name'data': data})
              

# job_map = {'request': request, 'confirm': confirm}

#     def retrieve_missing_data(self):
#         pass

#     def return_missing_information(self):
#         pass

#     def exectue_operation(self):
#         pass