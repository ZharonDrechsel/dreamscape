
# """ Introduction guidance messages for users when they first open the application. These messages will be displayed in the introduction section of the interface, providing users with helpful tips and instructions on how to navigate and use the features of the application effectively.
# The guidance messages can cover various aspects of the application, such as how to load files, navigate through different sections, utilize forecasting tools, and manage accounts. The goal is to enhance the user experience by offering clear and concise information that helps users get started quickly and efficiently.
# """
# messages = {
#     "new_user": {
#         "type": "text",
#         "content": {
#             "title": "Welcome Home!",
#             "message": "Looks like you're just getting started. If you're ever unsure what to do or need assistance finding anything, you can just ask for help and I'll do my best to guide you."
#         }
#     }
# }



# import spacy

# nlp = spacy.load("en_core_web_lg")

# phrase = "within my checking account"

# doc = nlp(phrase)

# for i, word in enumerate(doc):
#     print(word.lemma_.lower())

# files = None

# match files:
#     case files:
#         print(files) if files else print("no files")

parts = ["I", "don't", "know", "where", "in", "the", "system","to", "start"]
vocabuiary = []

# normalized = []
# for word in parts:
#     term = word
#     for key, variations in ANCHOR_KEYS.items():
#         if word.lower() in variations:
#             term = key
#             vocab.append(term)
#         normalized.append(term)
# sytem_vocab = { "departments": {"accounting" : {"transaction", "transactions", "accounts", "account",
#                                                 "incomes", "income", "expenses", "expense", "statements",
#                                                 "income statement", "balance sheet", "assets", "liabilities",
#                                                 "equity", "financial reports"},
#                                 "budgeting" :  {"spending", "allocation", "allocations", "planning", "goal",
#                                                 "goals", "saving goal", "goal setting", "habits", "budget",
#                                                 "budgeting", "weekly", "monthly", "biweekly", "bi-weekly"},
#                                 "system" :     {"system", "preferences", "app", "configure", "configuration",
#                                                 "configurations", "settings", "navigation", "operation",
#                                                 "system management", "interface", "commands"}} }

# guidance = { "orientation" : [ 'start', 'getting started', 'where to start', 'begin', 'lost', 'first',
#                               'do first', 'what first', 'what to to', 'confused'],
#             'navigation' :   ['navigate', 'naviagtion', 'pages', 'switch pages', 'get to', 'change sections',
#                               'lost', 'directions'],
#             'support' :     ['suport', 'help', 'stuck', 'confused', 'problems', 'problem', "isn't working",
#                              'not working']}
# pairs = ['guide']
# test = 'guide'
# for word in parts:
#     for term, subject in sytem_vocab.items():
#         for key, vocab in subject.items():
#             if word in vocab:
#                 vocabuiary.append(word)

# print(vocabuiary)
# context = []
# if test in pairs:
#     item = guidance
# else:
#     item = None
# for word in parts: 
#     print(word) 
#     for key, value in guidance.items():
#         if word in value:
#             context.append(word)

# print(context)
ANCHOR_KEYS = {
                'accounts':     ['account', 'accounts', 'acont', 'accunt', 'accont', 'balance', 'balances', 'balanse', 
                                'balence', 'balanc', 'ballance', 'ballances', 'balences', 'account balance', 
                                'accounts balance', 'accont number', 'accont number', 'accont name', 'account code',
                                'acccount', 'account number', 'account name', 'account type', 'account type', 'acconts types', 
                                'acount types', 'account types', 'account nam'],      # account management
                
                'transactions': ['transactions', 'transaction', 'transacion', 'transactoin', 'transactoins', 'trnsaction'
                                'transactons', 'transaction history', 'transaction record', 'transaction ledger',
                                'transaction number', 'transaction date', 'transaction amount', 'transctom amont', 'tranasaction amont',
                                'ttransactin numer', 'tranaction', 'transaction entry','transacton entries'],      # transaction management
                
                'income':       ['incomes', 'income', 'salary', 'salaries', 'payday', 'pay day', 
                                 'commission', 'commissions', 'commissions and bonuses', 'bonuses', 
                                 'bonus', 'comission', 'commision', 'commissoin', 'salry', 'salery', 'tax income',
                                 'icncome', 'tax return', 'paycheck',  'cash in'],      
    
                'expenses':     ['expense', 'expenses', 'bill', 'bills', 'fixed expense', 'expanse', 'expens', 'expence',
                                'fixed', 'payments', 'payment', 'allocations', 'recurrence', 'due', 'overdue', 'allocation'],      # expense management
    
                'reports':      ['reports', 'overview', 'info'],       # reporting/analytics
    
                'goals': ['goal', 'goals', 'plan'],        # savings goals
    
                'allocations': ['allocation', 'allocations', 'spending plan', 'distribution', 'funds'],        # budget allocations
                'settings': ['settings'],      # app settings/preferences
                'profile': ['profile'],       # user profile
                'system': ['system'],        # system-level operations
}

    

guidance = { "orientation" : ['getting started', 'where to start', 'start', 'begin', 'lost', 'first',
                            'do first', 'what first', 'what to to', 'confused'],
        'navigation' :   ['navigate', 'naviagtion', 'pages', 'switch pages', 'get to', 'change sections',
                            'lost', 'directions'],
        'support' :     ['suport', 'help', 'stuck', 'confused', 'problems', 'problem', "isn't working",
                            'not working']}

answer = { "confirm" : ['comfirm', 'confirmation', 'validate', 'verify', 'afirm', 'establish'],
        "respond" : ['respond']}

ANCHORS = {
    'transaction':  ('transactions', 'accounting'),
    'transactions': ('transactions', 'accounting'),
    'invoice':      ('invoices',     'business'),
    'payroll':      ('payroll',      'accounting'),
    'allocation':   ('allocations',  'budgeting'),
    'allocations':  ('allocations',  'budgeting'),
    'budget':       ('allocations',  'budgeting'),
}


SOCIAL_RESPONSES = ['guidance', 'answer']
RESONSES =[guidance, answer]
CONTEXT_MAP = list(zip(SOCIAL_RESPONSES, RESONSES ))
data = {'context': [], 'social_context': [], 'vocab': []}
parts = parts

vocab = []
votes = {}
term_sources = {}

normalized = []
for word in parts:
    term = word
    for key, variations in ANCHOR_KEYS.items():
        if word.lower() in variations:
            term = key
            vocab.append(term)
    normalized.append(term)
print(normalized)
for word in normalized:
    for speech_act, context in CONTEXT_MAP:
        for key, terms in context.items():
            if word.lower() in [t.lower() for t in terms]:
                print(word)
                votes[key] = votes.get(key, 0) + 1
                term_sources[speech_act] = key
                term_sources['expression'] = word.lower() 

print(f"[resolve] votes={votes}")