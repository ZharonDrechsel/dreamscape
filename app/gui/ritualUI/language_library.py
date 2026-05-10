



# EXPLORE = {
#     'en': {
#         'system': ['preferences','settings','help','support','contact','about'],
#         'finance': ['budget','goals','investments','savings','debt','income','expenses'],
#         'reports': ['financial statement','income statement','balance sheet','cash flow statement','net worth','taxes'],
#         'accounts': ['checking','savings','credit cards','loans','investments','assets','liabilities'],
#         'tools': ['calculators','currency converter','financial news','stock market','retirement, planner','tax estimator']
#     },
# }

# guidance = { "orientation" : ['getting started', 'where to start', 'start', 'begin', 'lost', 'first',
#                             'do first', 'what first', 'what to to', 'confused' 'started', 'get started'],
#             'navigation' :   ['navigate', 'naviagtion', 'pages', 'switch pages', 'get to', 'change sections',
#                             'lost', 'directions'],
#             'support' :     ['suport', 'help', 'stuck', 'confused', 'problems', 'problem', "isn't working",
#                             'not working'],
#             'process' :     ['process', 'guide', 'guidance', 'how', 'explain', 'describe', 'steps',  'procedure', 
#                              'approache', 'routine', 'technique', 'sequence', 'method', 'operation']}



# answer = { "confirm" : ['comfirm', 'confirmation', 'validate', 'verify', 'afirm', 'establish'],
#         "respond" : ['respond']}

# OPERATIONS = { 
#     'en': {
#         "orientation`": ['start','first', 'started','recommend','begin','go','get started'],
#         'analysis': ['analyze','review','evaluate','assess','examine','break down'],
#         'navigation': ['go to','open','navigate to','take me to','show me','where is','find','locate'],
#         'assistance': ['help','assist','support','guide', 'guidance', 'help me', 'guide me', 'assist me', 'support me']}   
# }
    


GUIDANCE = {"orientation" : { "offer_orientation_intro" : ["I can help you get started! let me check  your system status real quick.",
                                                    "Let me help you get oriented. I'll do a quick status check to see what you need.",
                                                    "That's okay, I can help you get started. Let me do a quick system check to see what your ledger looks like."],
                                        
                                "offer_transactions_orientation" : ["You can enter one transaction at a time in the comm. Provide the following information in any order:\n\ntype, i.e depost or purchase - amount -the primary acount you use, and the date.\n\n Alternitively you can access forms for mass entry with the Requests button."],
                                        
                                "offer_account_orientation" : ["You're accoun balances are empty. If you're just getting started, it's importatn to populate any balances before doing anything else.",
                                                                    "You can change all balances at once by using the form accessed near the your content directery. Or you can just enter the account name and amount into the comm."],
                               
                               "offer_allocations_orientation" : ["Allocations are added just like any other transaction or balance. You can use form accessed in the top corner, of enter all information into the comm"],
                                
                                "acknowledge_orientation_invite" : ["offer_orientation_intro"],
                                
                                "acknowledge_orientation_support" : ["offer_orientation_intro"],
                                
                                "provide_transactionss_orientation" : ["offer_transactions_orientation"],
                                
                                "offer_income_orientation" :  ["Incomes are classified by type and can be entered as recurring or non-recurring. Income forms are accessed in the 'Requests' button above. If you want to use the comm just enter 'add a new income source' or some alternative and I'll guide you through it.\n\nNote that incomes can be automated and have their own settings in the system settings option.",
                                                               "Income forms can be acccssed in the 'Requests' contatier above. Alternatively, use the comm to enter your detailed income information.\n\n. Incmes are automated and require a set up process, so jsut request an a new income entry to get started."],
                                "provide_inccome_orientation" : ["offer_income_orientation"],
                                
                                "offer_expenses_orientation"    :   ["Expenses are added by using the form, located above in the 'Requests' container, or by making a request in the comm.\n\nJust ask to enter a new expense and I'll guide you through it.",
                                                                     "You can add new fixed expenses with a form found in the 'Requests' container.\n\n  If you want to use the comm, I'll get your fiexed expense account set up, jsut let me know and we'll get started."],
                                "provide_expenses_orientation"  :   ["offer_expenses_orientation"]},


            "creation" :     {"offer_allocations_orientation" : ["Allocations are added just like any other transaction or balance. You can use form accessed in the top corner, of enter all information into the comm"],
                              "offer_transactions_orientation" : ["You can enter one transaction at a time in the comm. Provide the following information in any order:\n\ntype, i.e depost or purchase - amount -the primary acount you use, and the date.\n\n Alternitively you can access forms for mass entry with the Requests button."],
                              "explain_transactions_creation" :  ['Enter the following information into the comm in any order:\n\n\u2022 transaction type i.e. deposit, purchase, etc.\n\u2022 amount\n\u2022 date mm/dd/yyyy\n\u2022 primary accont - typically checking\n\u2022 description\n\nYou can also use forms accessed by the "requests" button above.',
                                                                      "You can enter one transaction at a time in the comm. Provide the following information in any order:\n\ntransaction type, the amount, the primary acount you use,the date, and a description if you want.\n\nAlternitively you can access forms for mass entry with the Requests button."],
                             "explain_income_creation"   :   ["offer_income_orientation"],
                                
                            "explain_expenses_creation" :   ["offer_expenses_orientation"],
                            "offer_income_orientation" :  ["Incomes are classified by type and can be entered as recurring or non-recurring. Income forms are accessed in the 'Requests' button above. If you want to use the comm just enter 'add a new income source' or some alternative and I'll guide you through it.\n\nNote that incomes can be automated and have their own settings in the system settings option.",
                                                               "Income forms can be acccssed in the 'Requests' contatier above. Alternatively, use the comm to enter your detailed income information.\n\n. Incmes are automated and require a set up process, so jsut request an a new income entry to get started."],
                                "provide_inccome_orientation" : ["offer_income_orientation"],
                                
                                "offer_expenses_orientation"    :   ["Expenses are added by using the form, located above in the 'Requests' container, or by making a request in the comm.\n\nJust ask to enter a new expense and I'll guide you through it.",
                                                                     "You can add new fixed expenses with a form found in the 'Requests' container.\n\n  If you want to use the comm, I'll get your fiexed expense account set up, jsut let me know and we'll get started."],
                                "provide_expenses_orientation"  :   ["offer_expenses_orientation"]},
            
            "retrieval" :       {"offer_orientation_retrieval"   :  ["If you want I can can display some detailed instructions on how to make entries and access content.",
                                                                    "Would you like an orientation presentation to get you started?"]},
            "invite"    :       {"acknowledge_orientation_invite" : ["offer_orientation_intro"]},
            "revision"  :       {"explain_accounts_revision" : ["You're accoun balances are empty. If you're just getting started, it's importatn to populate any balances before doing anything else.",
                                                                    "You can change all balances at once by using the form accessed near the your content directery. Or you can just enter the account name and amount into the comm."]}}

INFORMATION = {"creation"  :   {"explain_transactions_creation" :  ['Enter the following information into the comm in any order:\n\n\u2022 transaction type i.e. deposit, purchase, etc.\n\u2022 amount\n\u2022 date mm/dd/yyyy\n\u2022 primary accont - typically checking\n\u2022 description\n\nYou can also use forms accessed by the "requests" button above.',
                                                                      "You can enter one transaction at a time in the comm. Provide the following information in any order:\n\ntransaction type, the amount, the primary acount you use,the date, and a description if you want.\n\nAlternitively you can access forms for mass entry with the Requests button."],
                                
                                "explain_income_creation"   :   ["offer_income_orientation"],
                                
                                "explain_expenses_creation" :   ["offer_expenses_orientation"]},
                                
              "revision"      :    {"explain_accounts_revision"    :   ["You're accoun balances are empty. If you're just getting started, it's importatn to populate any balances before doing anything else.",
                                                                    "You can change all balances at once by using the form accessed near the your content directery. Or you can just enter the account name and amount into the comm."]},
                                
              "deletion"      :   {"explain_budgeting_deletion"     :   ["Allocations are added just like any other transaction or balance. You can use form accessed in the top corner, of enter all information into the comm"],
                                   
                                   "explain_income_creation"    :   ["offer_income_orientation"]},
                                
            }




ACKNOWLEDGEMENTS = {"greet"   : { "offer_greeting_acknowledgement" : ["Hello.", "Welcome!", "Glad you're here!"], 
                                "Offer_dismissal_acknowledgement" : ["Goodbye", "Ok, Goodbye", "See you next time."]},       
                                
                    "invite"    : {"acknowledge_orientation_invite" : ["offer_orientation_intro"],
                                   "acknowledge_support_complaint"  : ["offer_orientation_intro"],
                                   "acknowledge_orientaton_support" : ["offer_orientation_introw"]},
                    "retrieval" : {"acknowledge_support_complaint"  : ["offer_orientation_intro"],
                                   "acknowledge_orientaton_support" : ["offer_orientation_introw"]}}

EXPLINATION = {"procedures" : { "provide_transactions_explination": ['Enter the following information into the comm in any order:\n\n transaction type - amount - date -primary accont -description\nn You can also use forms accessed by the "requests" button above.'],
                               "provide_account_balance_explination": ["Use the forms above for mass entry.  or simply enter 'updata account name amount'"]}}



MESSAGING = {"greeting" :               { "intro" :           ["Looks like you're just getting started! Use the communication panel at the bottom to ask for help, make requests, or just chat. I'm here to help you get the most out of the app and guide you through any questions you have. Just ask!",
                                                                "Welcome! To get you started, anything you need to know, just ask in the communication panel at the botom. I can guide you from there."]},

            "offer_intro_orientation" : {"no_proficiency" :     ["Your ledger is currently empty. Adding some account balances is a good starting point."
                                                                "\n\nThe account form can be accessed throught the small antenna icon or enter individual accounts in the comm."],
                                        "leanring_proficiency": ["Looks like you're all set up with your accounts. If you need anything specific, just ask!"]
                          }
}

RETRIEVAL = {"support"  :   { "acknowledge_support_complaint"  : ["offer_orientation_intro"],
                                   "acknowledge_orientaton_support" : ["offer_orientation_introw"]}}

# INFORMATION = {"transactions"   :   {"explain_transactions_process" : 
#                                      ["You can enter one transaction at a time in the comm. Provide the following information in any order:\n\ntype, i.e depost or purchase - amount -the primary acount you use, and the date.\n\n Alternitively you can access forms for mass entry with the Requests button."],
                                    
#                                     "explain_accounts_process": 
#                                     ["Use the forms above for mass entry.  or simply enter 'updata account name amount'"]}}



PROCESS = {"creation"      :   { "explain_transactons_creation"  :   [],
                                "explain_accounts_process"     :   []},
            "revise"      :       {"explain_transactions_revise":    [],
                                 "explain_accounts_revise" :   []},
            "calculate"     :   {"explain_budget_calculations"  :   []}}



# if 'complaint' + 'request':
#     suggestion = 'guidance'
# if 'complain' + 'question':
#     suggestion = 'guidance ?'
# if 'complain' + 'statement':
#     suggestion = 'acknowledge'










EXPRESSIONS = {
    'en': {
        'greeting': ['hello','hi','hey','greetings','welcome','good morning','good afternoon','good evening'],
        'gratitude': ['thank you','thanks','appreciate it','grateful','thankful'],
        'farewell': ['goodbye','bye','see you later','take care','farewell'],
        'confirmation': ['yes','yeah','yep','sure','absolutely','definitely'],
        'negation': ['no','nope','nah','not really', 'negative'],
        'guidance': ['lost', 'confused', 'stuck', 'help', 'assist', 'guide', 'support']
    }}


DEPARTMENTS = {
    'en': {
        "system" : ['preferences','settings','help','support','contact','about'],
        "accounting" : ['transactions','accounts','ledgers','journals','reconciliation','reporting'],
        "budgeting" : ['budget', 'budgeting', 'savings goal', 'spending', 'budget creation','budget tracking','budget analysis','forecasting','expense management'],
        'investments' : ['stocks','bonds','mutual funds','real estate','portfolio management','investment strategy','risk assessment'],
        'taxes' : ['tax preparation','tax planning','deductions','credits','filing','tax laws','tax optimization'],
        'financial_planning' : ['retirement planning','estate planning','education funding','insurance planning','financial goals','wealth management','cash flow management']
    }}


SOCIAL_MAP = { " "}

SOCIAL_RESPONSES = ['guidance', 'answer', 'greeting', 'acknowledge']
# CONTEXT_MAP = list(zip(SOCIAL_RESPONSES, RESONSES, INTRO_PACKAGE ))
CONTEXT_MAP = {'guidance': GUIDANCE, 'messaging': MESSAGING, "information": INFORMATION, 
               "acknowledgement": ACKNOWLEDGEMENTS, "retrieval": RETRIEVAL}


"What should I do first?"
"How do I get started?"
"What can you do?"
"What features do you have?"
"Can you help me with something?"
"How do I get around here?"
"What can you help me with?"
"What do you recommend I do?"
"Where should I start?"




# SOCIAL_CONTEXTS = {
#     'en': {
#         'greeting': ['hello','hi','hey','greetings','welcome','good morning','good afternoon','good evening'],
#         'gratitude': ['thank you','thanks','appreciate it','grateful','thankful'],
#         'farewell': ['goodbye','bye','see you later','take care','farewell'],
#         'confirmation': ['yes','yeah','yep','sure','absolutely','definitely'],
#         'negation': ['no','nope','nah','not really', 'negative'],
#         'guidance': ['lost', 'confused', 'stuck', 'help', 'assist', 'guide', 'support']
#     }}

# SOCIAL_INTENTS = ['interact', 'confront']

# SOCIAL_QUES = ['greeting', 'gratitude', 'farewell', 'confirmation', 'negation', 'guidance']
# CONFRONTATIONAL_QUES = ['harass']
# SOCIAL_CONFRONTATIONS = {
#     'en': {
#         'harass': ['jerk']
#     }
# }

# SOCIAL_MAP = [SOCIAL_CONTEXTS, SOCIAL_CONFRONTATIONS]
# QUE_MAP =  [SOCIAL_QUES , CONFRONTATIONAL_QUES]

# wave_map = list(zip(SOCIAL_INTENTS, SOCIAL_MAP))
# keys_map = list(zip(SOCIAL_INTENTS, QUE_MAP))



# state_verbs = ['am', 'are', 'was', 'were', 'being', 'been', 'had been', 'have been', 'having been', 'is', ]

# ORIENTATION = {"getting_startetd": []}

# test = {"orientation": ['first', 'start', 'starting', 'getting started', 'to start', 'begin',
#                         'teach', 'explain how']}


# be_pattern = "Noun" + "be" + "adj or time/place"

# import re

# pattern = re.compile()

#         self.pattern = re.compile(
#             r"^#(?P<role>\w+)"          # role after #
#             r"<<(?P<message>.*?)>>")     # recipient after @




ORIENTATION = { "new_user_orientation": {"first_getting_started": {"If you're stuck on getting started, I can "
"help guide you in the right direction and get you more comfortable with using the interface. First, let me check "
"your financial environment to see what it looks like."},

"new_user_status_check": ["Work on this"]}}



# Install the library first:
# pip install pyspellchecker

from spellchecker import SpellChecker

# def find_misspelled_words(text):
#     # Initialize spell checker (default language: English)
#     spell = SpellChecker()

#     # Split text into words and find misspelled ones
#     words = text.split()
#     misspelled = spell.unknown(words)

#     return misspelled

# if __name__ == "__main__":
#     sample_text = "Ths is a smple txt with sme misspelled wrds."
#     misspelled_words = find_misspelled_words(sample_text)

#     if misspelled_words:
#         print("Misspelled words found:")
#         for word in misspelled_words:
#             print(f" - {word} (suggestions: {SpellChecker.candidates(word)})")
#     else:
#         print("No misspelled words found.")

# spell = SpellChecker()
# sample_text = "I bougt groceries today for 1000 dollers."
# words = sample_text.split()
# misspelled = spell.unknown(words)
# print(words)
# print(misspelled)
# for word in misspelled:
#     print(f" - {word} (suggestions: {spell.candidates(word)})")

# text = "Ths is a smple txt."
# blob = TextBlob(text)

# corrected_text = blob.correct()
# print("Original:", text)
# print("Corrected:", corrected_text)
# pendencies.

# Import necessary libraries
# import nltk
# from transformers import pipeline

# # Initialize NLTK tokenizer (for preprocessing)
# nltk.download('punkt')
# from nltk.tokenize import word_tokenize

# # Use a transformer-based model for language output
# generator = pipeline('text-generation', model='gpt2')

# # Helper function to preprocess input
# def preprocess_input(user_input):
#     tokens = word_tokenize(user_input)  # Tokenization
#     return " ".join(tokens)

# # Function to generate dynamic output
# def generate_output(processed_input, max_length=100):
#     result = generator(processed_input, max_length=max_length, num_return_sequences=1)
#     return result[0]['generated_text']

# # Dynamic language engine loop
# def run_language_engine():
#     print("Welcome to the Dynamic Python Language Engine! Type 'exit' to quit.")
#     while True:
#         user_input = input("You: ")
#         if user_input.lower() == 'exit':
#             print("Exiting... Goodbye!")
#             break

#         processed_input = preprocess_input(user_input)  # Process input dynamically
#         response = generate_output(processed_input)      # Generate response dynamically
#         print(f"Engine: {response}")

# # Main execution
# if __name__ == "__main__":
#     run_language_engine()

# value = True
# one = False

# pairs = (value, one)

# match pairs:
#     case (True, True, True, True, True):
#         pass

# two = {'followup': False}

# import spacy
# import nltk
# nlp = spacy.load("en_core_web_lg")
# toks = nltk.word_tokenize(ORIENTATION_PACKAGE['orientation']['intro'][4])
# intro_toks = nltk.word_tokenize(MESSAGING['greeting']['welcome'][0])
# words = nltk.pos_tag(toks)
# print(words)
# print(intro_toks)
# doc = nlp(ORIENTATION_PACKAGE['orientation']['intro'][4])
# aux_tokens = [t for t in doc if t.dep_ == "aux" or t.tag_ == "MD"]
# subj_tokens = [t for t in doc if t.dep_ in ("nsubj","nsubjpass")]
# if aux_tokens and subj_tokens and aux_tokens[0].i < subj_tokens[0].i:
#     print(aux_tokens)
# print(aux_tokens)
# print(subj_tokens)