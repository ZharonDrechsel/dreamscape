from PySide6.QtCore import QObject, Signal
import random


# class BusinessRules:
#     def __init__():

    
#         def prepare_request():
#             raise NotImplementedError
#         def apply_response():
#             raise NotImplementedError


# class AccountingRules(BusinessRules):
#     def __init__():
#         super().__init__()








# class BudgetingRules(BusinessRules):
#     def __init__(self):
#         super().__init__()


# class HRRules(BusinessRules):
#     def __init__(self):
#         super().__init__()





class Logistics(QObject):

    # accounting_rules = AccountingRules()
    # budget_rules = BudgetingRules()
    # hr_rules = HRRules()

    def __init__(self, data_stream, job = None, file_acceess: str = None, department_request = None):

        self.job_number = 0
        self.data_stream = data_stream if data_stream else None
        self.job = job if job else None
        self.file_access = file_acceess if file_acceess else None

        self.department_request = department_request if department_request else None  # the sent out data request
        self.request_type = None
        self.action_type = None


        self.data_stream.confirmation.connect(self.confirm_question)
        # self.data_stream.resolve.connect(self.finalize)
        

        


    # def _set_logistics(self, message, request_type = None, action = None):
    #     self.department_request = message
    #     self.request_type = request_type
    #     if action:
    #         self.action_type = action




    def retrieve_information(self, message, quantity = 1, access_key = None):
        folder = None
        if message[self.department_request['placeholder']]:
            folder = self.department_request['data'][self.department_request['placeholder']]

        try:
            check = message[self.department_request['placeholder']][0]
        except IndentationError:
            check = None

        if check and check not in folder:
            folder.append(check)

        else:
            return
        

        
    def confirm_question(self, confirmed: bool):
        if confirmed:
            if self.department_request:
                confirm_process = confirmations['accounting']['confirm_income']['actions']['confirm']
                key = confirmations['accounting']['confirm_income']['key']
                action_message = random.choice(missing_data[key])
                # self.data_stream.request_information({"message": action_message, 'context': confirm_process,
                #                                     "placeholder": self.file_access,
                #                                 'slot': self.department_request['slot']})
            
    def create_job(self): 
        if self.job:
            key = next(iter(self.job))
            actions = process_map[key]
            message = random.choice(actions[self.job[key]])
        if self.data_stream:
            self.data_stream.request_information(message = message, context = 'missing_account', pending = self.department_request)



# operation = Logistics({'job': 'confirim'})
# operations.set_logistics(message = 'Is this for an incoe deposit?', context = 'missing_account_name', placeholder = 'account_name')

confirmations ={"accounting": { 'confirm_income': {'actions': {'confirm': 'get_account_name', 'deny': 'deposit_cash'}, 'key': 'missing_income_account'},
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




confiirm_process = {"confirm_income_deposit": ["Is this going to be an income deposit?", "Are you making an income deposit or straight cash?"]}
process_map = { 'confirm_process': confiirm_process }