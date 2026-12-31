
import random


CONFIRMATIONS = { 'confirm_income_deposit': {'confirm': {'information_request':'request_income_account'}, 'deny':{ 'proceed': 'confirm_cash_deposit'} },
                 'confirm_transaction': {'confirm': {'information_request':'request_income_account'}, 'deny':{ 'proceed': 'confirm_cash_deposit'} },
                 'confirm_balance': {'confirm': {'information_request':'request_income_account'}, 'deny':{ 'proceed': 'confirm_cash_deposit'} },
                 'confirm_edit': {'confirm': {'information_request':'request_income_account'}, 'deny':{ 'proceed': 'confirm_cash_deposit'} },
                 'confirm_process': {'confirm': {'information_request':'request_income_account'}, 'deny':{ 'proceed': 'confirm_cash_deposit'} },
                 'confirm_cash_deposit': {'confirm': {'information_request':'request_income_account'}, 'deny':{ 'proceed': 'confirm_cash_deposit'} }}


INVITE = { "invite_transactions_description"    :   ["If you'd like to enter transaction notes enter them now or enter to process.",
                                                         "You can enter a description if you like. Just press enter to process without one."]}

ACCOUNTING_PROCESS = {1: {"context": {'confirmations': 'confirm_income_deposit'}, 'reference': 'account_name'}}



REQUEST = {
    "request_account_name":         ["Can you please provide an account name so I can proceed?",
                                    "What is the account name?",
                                    "I need an account name in order to process the request", 
                                    "What's the account name, please."],

    "request_transaction_type":     ["What type of transaction is this?",
                                    "Can you please provide the type of transaction, i.e purchase, deosit, etc",
                                    "I can't create a transaction without a transaction type can you please enter it now?"],
    "request_income_account":       ["Can you provide the income type, i.e salary, tax refunds, etc?",
                                     "What type of inncome is this?",
                                     "What is the type of income for this transaction?"],
    
    "request_amount":               ["Can you please provide an amount?.",
                                     "What is the transacton amount?",
                                     "Provide an amount, please.."], 

    "request_name":                 ["Will you please provide a name or source for me to continue.", 
                                     "Can you please provide an name for yourrequest?"
                                     ],

    "request_frequency":            ["Can you please provide a frequency i.e 'monthly', 'weekly', or 'biweekly'?",
                                     "Woud you like to set the recurrence to 'weekly', 'monthly', 'bi-weekly', or 'monthly'?",
                                     "Please provide a frequency to complete your request."],

    "request_necessity":             ["Can you tell me if this is a want or a need please.",
                                     "Is this expense a want or a need?",],

    "request_balance_amount":       ['How much would you like to change the balance to?',
                                     "What is the new balance amount?",
                                     "Pleas provide a balance for the amount"], 
                                    
    "request_secondary_account_name":   ["Can you please provide a second account to continue?",
                                         "Please provide the second account to update so I can keep the books even.",
                                         "What is the account name for the double entry account?",
                                         "I need a second account so I can keep the debits and credits accurate."],
    "request_cashflow_information":       ["There was some informaton I wasn't able to extract. Please provice the following information:",
                                         "Sorry I couldn't collect al of the need information. Could you provide the the folliowing information, please:",
                                         "Some infomration is still needed to finalize the inome. Please provide the these fields:"]

}







CONFIRMATION_MESSAGES = {"confirm_income_deposit":      ["Is this going to be an income deposit?"],
                        "confirm_recurrence":            ["Is this a recurring expense or income?",
                                                        "Would you lke to set the recurrence?",
                                                        "Will this recurring?"],
                        "confirm_process":              ["Would you like to continue the process?",
                                                        "Is it okay with you to continue?",
                                                        "Should should I continue the process?"],
                        "confirm_transaction":          ["Is this the correct transaction entry?",
                                                        "Can you please confirm the transaction?",
                                                        "Does the transaction and all its information look corect?"]}


PROCESS_MAP = { 'confirmation': CONFIRMATION_MESSAGES, "information_request": REQUEST, "system_invite": INVITE}



















PROCESSES = None

def get_message_context( request ):
    key = next(iter(request))
    actions = PROCESS_MAP.get(key, None)
    if actions:
        message = random.choice(actions[request[key]])
        return message
    return None


def get_confirmation_message(info: dict, confirmed = False):
    print(f"Source:   {__name__}   method:  get_confirmation_message ")
    print("the context messages requested")
    print(info)
    key = next(iter(info))
    print(f"extracted the process  :   {key}")
    request = info.get(key, None)
    print(f"the request value = {request}")


    log = CONFIRMATIONS.get(request, None)
    print("should be")
    

    if not log:
        return
    print(f"accessing log:  {log}")

    if confirmed:
        print("getting confirmation steps.....")
        next_step = log.get('confirm', None)
        print(next_step)

        print("Found steps, checking subject matter.....")
        subject = next(iter(next_step))
        print(subject)
        print("accessing the library........")
        library = PROCESS_MAP[subject]
        print(library)
        action_message = random.choice(library[next_step.get(subject, None)])
        print(action_message)
        return action_message
    else:
        pass

    # if self.data_stream:
    #     self.data_stream.request_information(message = message, context = 'missing_account', pending = self.department_request)