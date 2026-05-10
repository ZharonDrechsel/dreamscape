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

