missing_data = { "request_account_name": ["I can't recognize an account name.\n"
                 "Please provide an identifying name to continue",
                 "What is the name new entry?",
                 "Could you provide an identifying name so I can\n"
                 "set up your new item."],
                 
                 "request_frequency": { "form": 'direct', 'options': ["How often would you like to allocate funds to your expense?",
                                     "What is the frequeny of this new allcation?",
                                     "Could you please provide the fruequency of your\n"
                                     "spending for this allocation?"] },
                "request_amount": ["What is the amount for the.........",
                                   "Can you pleas provide an amount soI can process the action.",
                                   "I need an amoun in order to finsih processsing."],
                "request_deposit_type": {'form': 'modal', 'options': ["Is this depoist for a salary or a simple cash deposit?",
                                         "Is this going to be a salary or other form of income?"]}}


ACCOUNTING_RULES = {'yes': 'request_account_name', 'no': 'add cash to the list, or rather compute without a secondary.'}
