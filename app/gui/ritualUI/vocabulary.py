import re



# ==================================================
#           PATTERN MATCHES and DETERMINANTS
# ===================================================

POL_REQ = 'please'
WH = re.compile(r"^(who|what|where|when|why|how)\b", re.I)
REQ_YOU = re.compile(r"\b(can|could|will|would|may|might|should|shall|must)\s+you\b", re.I)
REQ_SELF = re.compile(r"\b(can|could|may|might|should|shall|must|do|would)\s+I\b", re.I)
REQ_WE = re.compile(r"\b(can|could|should|will|would|may|might|shall|must)\s+we\b", re.I)
MODAL = re.compile(r"^(can|could|will|would|may|might|should|shall|must|is)\b", re.I)

# Determiners for questions
WH_STARTERS = ["who","what","where","when","why","how","which","whom","whose"]

# Determiners for requests
# REQ_STARTERS = ["can","could","will","would","may","might","shall","should","must",
#                 "do","did","is","are","was","were","have","has","had"]

REQ_STARTERS = ["can","could","will","would","may","might","shall","should","must"]

FIXED_REQ  = ["can", "could", "will", "would", "may", "might", "shall", "should"]
REQUEST_STARTERS = {
    "wh_starters": re.compile(r"^(who|what|where|when|why|how)\b", re.I),
    "you_starters": re.compile(r"\b(can|could|will|would|may|might|should|shall|must)\s+you\b", re.I),
    "we_starters": re.compile(r"\b(can|could|should|will|would|may|might|shall|must)\s+we\b", re.I),
    "modal_starters": re.compile(r"^(can|could|will|would|may|might|should|shall|must|is)\b", re.I),
    "self_starters":  re.compile(r"\b(can|could|may|might|should|shall|must|do|would)\s+I\b", re.I),
    "req_starters" : ["can","could","will","would","may","might","shall","should","must",
                    "do","did","is","are","was","were","have","has","had"]
}

PARTS_OF_SPEECH = {
    "conjunctions": ["and", "but", "or", "nor", "than"],
    "prepositions": ["for", "as", "in", "by", "at", "to", "from", "after", "before", "during", "with",  "without", 
                     "near", "up", "down", "left", "right", "upwards", "downwards", "upward", "downward", 
                     "over", "under", "within", "against", "along", "among", "amongst", "apart", "around", 
                     "beneath", "beside", "besides", "circa", "prior", "around", "since", "through", "throughout", 
                     "til", "upon", "versus", "with", "wihtout"],
    "auxillaries": ["can", "could", "will", "would", "may", "might", "shall", "should", "must", "do", "don't", "be"
                    "been", "being", "has", "had", "have", "are", "am", "was", "is", "did", "be""did", "does","ought", 
                    ],
    "pronouns": ["i", 'it', "we", 'they', 'them', 'us', 'me', 'my', 'our', 'he', 'his', 'her', 'she', 'mine', 'our', 'their', "it,"
                "yourself", "himself", "herself", "myself", "themselves", "ourselves", "them", "those", "these", "itself", 
                "mine", "yours", "theirs", "ours", "whom", "whose", "who", "that", "that", "anyone", "anybody", "whomever", "whatever",
                "whatever", "anyone", "anybody", "everybody", "each", "anything"],
    "formalities": ["undoubtedly", "surely", "indeed", "invariably", "unfortunately", "certainly", "arguably", "fortunately", "reportedly", "ultimately", "however",
                    "mainly", "principally", "require"],
    "subordinates": ["if", "as",  "when", "that", "because", "although", "despite", "however", "when", "since", 
                       "before", "after", "during", "everytime", "whenever", "anytime", "just", "even", "unless",
                       "so", "until", "while", "despite", "after", "around", "except", "rather", "except", "while",
                       "whether", "wherever", "whereas", "since"],
    "relatives": ["whom", "whose", "who", "that", "which"]}


conj = ["and", "but", "or", "if", "because", "when", "while", "although"]
preps = ["for", "after", "before", "during", "with", "without"]
aux = ["can", "could", "will", "would", "may", "might", "shall", "should", "must"]
pron = ["i", "we", 'they', 'them', 'us', 'me', 'my', 'out']
mod = ["a", "an", "that", "those", "these", "all", "any", "each", "both", "enough", "either", "every", "few", "fewest", "fewer", "both", "many", "half", "lots", "many", "more", "none"]

# ===============================================
#               VOCABULARY
# ===============================================

# ------------- bigrams and trigrams (spell check) -----------------
TRIGRAMS = { 
        "transactions":    ["tra", "ran", "ans", "nsa", "sac", "act", "cti", "tio", "ion", "ons"],
        "accounts" :       ["acc", "cco", "cou", "oun", "unt"],
        "allocations" :    ["all", "llo", "loc", "oca", "cat", "ati", "tio", "ion", "ons"],
        "budgeting" :      ["bud", "udg", "dge", "get", "eti", "tin", "ing"],
        "system" :         ["sys", "yst", "ste", "tem"],
        "income" :         ["inc", "nco", "com", "ome"],
        "expenses" :       ["exp", "xpe", "pen", "ens", "nse", "ses"], 
        "analytics" :      ["ana", "nal", "aly", "lyt", "tic", "ics"],
        "planning" :       ["pla", "lan", "ann", "nni", "nin", "ing"]}



RECURRENCE = {  
        "weekly" :      ["we", "ee", "ek", "kl", "ly"],
        "monthly" :     ["mo", "on", "nt", "th", "hl", "ly"],
        "quarterly" :   ["qu", "ua", "ar", "rt", "te", "er", "rl", "ly"],
        "bimonthly" :   ["bi", "im", "mo", "on", "nt", "th", "hl", "ly"],
        "yearly" :      ["ye", "ea", "ar", "rl", "ly"]}


ACTIONS = {     
        'create':           ['cr', 'ea','re', 'at', 'te'], 
        'enter':            [ 'en',  'nt', 'te', 'er'], 
        'insert':           [ 'in',  'ns', 'se', 'er','rt',], 
        'record':           ['re', 'ec', 'co', 'or', 'rd' ], 
        'delete':           ['de', 'el', 'le', 'et',  'te'], 
        'remove':           ['re', 'em', 'mo', 'ov', 've'], 
        'erase':            ['er', 'ra', 'as', 'se', 'ra'], 
        'clear':            ['cl', 'le', 'ea', 'ar'], 
        'drop':             ['dr', 'ro', 'op'], 
        'cancel':           ['ca',  'an', 'nc', 'ce', 'el'], 
        'open':             ['op', 'pe', 'en'], 
        'close':            ['cl', 'lo', 'os', 'se',], 
        'switch':           ['sw', 'wi', 'it', 'tc', 'ch', ], 
        'navigate':         ['na', 'av', 'vi', 'ig', 'ga', 'at', 'te'], 
        'view':             ['vi', 'ie', 'ew'], 
        'show':             ['sh', 'ho', 'ow'], 
        'display':          ['di', 'is', 'sp', 'pl', 'la', 'ay'], 
        'list;':            ['li','is', 'st',], 
        'find':             ['fi', 'in', 'nd' ], 
        'search':           ['se', 'ea', 'ar', 'rc', 'ch'], 
        'lookup':           ['lo', 'oo', 'ok', 'ku', 'up'], 
        'project':          ['pr', 'ro', 'oj', 'je', 'ec', 'ct'], 
        'change':           ['ch', 'ha', 'an', 'ng', 'ge'], 
        'modify':           ['mo', 'od', 'di', 'if', 'fy'], 
        'adjust':           ['ad', 'dj', 'ju',  'us', 'st', ], 
        'update':           ['up', 'pd', 'da', 'at', 'te' ], 
        'alter':            ['al', 'lt',  'te', 'er'], 
        'revise':           ['re', 'ev', 'vi', 'is', 'se'], 
        'edit':             ['ed', 'di', 'it'], 
        'redo':             [ 're', 'do', 'ed'],
        'calculate':        ['ca', 'al', 'lc', 'cu' 'ul', 'la', 'at', 'te' ], 
        'compute':          ['co', 'om',  'mp', 'pu', 'ut', 'te'], 
        'analyze':          ['an', 'na', 'al', 'ly', 'yz', 'ze'], 
        'summarize':        ['su', 'um', 'mm', 'ma', 'ar', 'ri', 'iz', 'ze'], 
        'total':            ['to',  'ot', 'ta', 'al'], 
        'compare':          ['co', 'om', 'mp', 'pa', 'ar', 're'], 
        'confirm':          ['co',  'on', 'nf', 'fi', 'ir', 'rm'], 
        'undo':             ['un', 'nd', 'do'], 
        'save':             ['sa',  'av', 've'], 
        'apply':            ['ap', 'pp', 'pl', 'ly'],
        'checking':         ['ch', 'he', 'ec', 'ck', 'ki', 'in', 'ng'], 
        'savings':          ['sa', 'av', 'vi', 'in', 'ng', 'gs'], 
        'business':         ['bu', 'us', 'si', 'in', 'ne', 'es', 'ss'], 
        'assets':           ['as', 'ss', 'se', 'et', 'ts'], 
        'liabilities':      ['li', 'ia', 'ab', 'bi', 'il', 'li', 'it', 'ti', 'ie', 'es'], 
        'equity':           ['eq', 'qu', 'ui', 'it', 'ty'], 
        'receivable':       ['re', 'ec', 'ce', 'ei', 'iv', 'va', 'ab', 'bl', 'le'], 
        'depreciation':     ['de', 'ep', 'pr', 're', 'ec', 'ci', 'ia', 'at', 'ti', 'io', 'on'], 
        'supplies':         ['su', 'up', 'pp', 'pl', 'li', 'ie', 'es'], 
        'education':        ['ed', 'du', 'uc', 'ca', 'at', 'ti', 'io', 'on'], 
        'transportation':   ['tr', 'ra', 'an', 'ns', 'sp', 'po', 'or', 'rt', 'ta', 'at', 'ti', 'io', 'on'], 'rent': ['re', 'en', 'nt'], 
        'insurance':        ['in', 'ns', 'su', 'ur', 'ra', 'an', 'nc', 'ce'], ''
        'prepaid':          ['pr', 're', 'ep', 'pa', 'ai', 'id'], 
        'property':         ['pr', 'ro', 'op', 'pe', 'er', 'rt', 'ty'], 
        'vehicle':          ['ve', 'eh', 'hi', 'ic', 'cl', 'le'], 
        'expenses':         ['ex', 'xp', 'pe', 'en', 'ns', 'se', 'es'], 
        'income':           ['in', 'nc', 'co', 'om', 'me'],
        "weekly" :          ["we", "ee", "ek", "kl", "ly"],
        "monthly" :         ["mo", "on", "nt", "th", "hl", "ly"],
        "quarterly" :       ["qu", "ua", "ar", "rt", "te", "er", "rl", "ly"],
        "bimonthly" :       ["bi", "im", "mo", "on", "nt", "th", "hl", "ly"],
        "yearly" :          ["ye", "ea", "ar", "rl", "ly"],
        "cash" :            ["ca", "cs", "sh"],
        "spending":         ["sp", "pe", "en", "nd", "di", "in", "ng"]  

}


# ACCOUNTING_TERMS = {  
#     'checking':         ['ch', 'he', 'ec', 'ck', 'ki', 'in', 'ng'], 
#     'savings':          ['sa', 'av', 'vi', 'in', 'ng', 'gs'], 
#     'business':         ['bu', 'us', 'si', 'in', 'ne', 'es', 'ss'], 
#     'assets':           ['as', 'ss', 'se', 'et', 'ts'], 
#     'liabilities':      ['li', 'ia', 'ab', 'bi', 'il', 'li', 'it', 'ti', 'ie', 'es'], 
#     'equity':           ['eq', 'qu', 'ui', 'it', 'ty'], 
#     'receivable':       ['re', 'ec', 'ce', 'ei', 'iv', 'va', 'ab', 'bl', 'le'], 
#     'depreciation':     ['de', 'ep', 'pr', 're', 'ec', 'ci', 'ia', 'at', 'ti', 'io', 'on'], 
#     'supplies':         ['su', 'up', 'pp', 'pl', 'li', 'ie', 'es'], 
#     'education':        ['ed', 'du', 'uc', 'ca', 'at', 'ti', 'io', 'on'], 
#     'transportation':   ['tr', 'ra', 'an', 'ns', 'sp', 'po', 'or', 'rt', 'ta', 'at', 'ti', 'io', 'on'], 'rent': ['re', 'en', 'nt'], 
#     'insurance':        ['in', 'ns', 'su', 'ur', 'ra', 'an', 'nc', 'ce'], ''
#     'prepaid':          ['pr', 're', 'ep', 'pa', 'ai', 'id'], 'property': ['pr', 'ro', 'op', 'pe', 'er', 'rt', 'ty'], 'vehicle': ['ve', 'eh', 'hi', 'ic', 'cl', 'le'], 'expenses': ['ex', 'xp', 'pe', 'en', 'ns', 'se', 'es'], 'income': ['in', 'nc', 'co', 'om', 'me']}


# ------------ TERMS and ANCHORS----------------

ACCOUNTING_FIELDS = ['accounts receivable', 'prepaid insurance', 
                      'prepaid rent', 'equipment office', 'equipment production', 
                      'accumulated depreciation_electronics', 
                      'accumulated depreciation vehicle', 'accumulated depreciation equipment office', 
                      'accumulated depreciation equipment production', 'accumulated depreciation property', 
                      'credit cards', 'accounts payable', 
                      'short term loans', 'long term loans', 'unearned fees', 
                      'taxes payable', 'wages payable', 'common stock', 
                      'retained earnings', 'net income', 'dividends', 'owners draw', 
                      'salary', 'interest', 'sales revenue', 'rent income', 
                      'capital gains', 'tax returns', 'commission and bonuses', 
                      'maintenance and repairs',  'property tax',
                      'vehicle expense', 'supplies expense', 'office equipment expense',
                      'production equipment expense', 
                      'electronics expense', 'property expense', 
                      'depreciation property', 'depreciation office equipment', 
                      'depreciation vehicle', 'depreciation electronics', 
                      'depreciation production equipment', 'cost of goods sold', 
                      'payroll tax', 'advertising and marketing',
                      'bank fees', 'professional fees', 'income account', 'income accounts', 'expense accounts', 'expense account']



# domain action verbs
MODIFICATION  =        ['change', 'set', 'modify', 'adjust', 'update', 'alter', 'revise','edit'] 
CREATION =             ['new', 'add', 'create', 'enter', 'insert', 'record']
DELETION =             ['delete', 'remove', 'cut', 'erase', 'clear', 'drop', 'cancel']
RETRIEVAL =            ['view', 'see', 'get', 'show', 'display', 'list;', 'find', 'search', 'lookup', 'check', 'project']
ANALYSIS =             ['calculate', 'compute', 'analyze', 'summarize', 'total', 'compare']
NAVIGATION =           ['open', 'close', 'go to', 'switch to', 'navigate']
CONFIRMATION_CONTROL = ['confirm', 'cancel', 'undo', 'save', 'apply']
ORIENTATION =          [ 'start', 'begin', 'lost', 'first', 'confused', 'guide', 'guidance',
                        'orientation',  'getting started', 'where to start', 'not sure',
                        'do first', 'what first', 'what to to', 'get started', 'where to start']


OPERATIONS = ['create', 'retrieve', 'update', 'delete', 'analyze', 'navigate', 'confirm', 'cancel', 'undo', 'save', 'apply',
              'bought', 'spent', 'paid', 'purchased', 'grabbed', 'picked up', 'received', 'earned', 'deposited', 'got paid', 'received', 'earned', 'got paid', 'deposited',
              'calculate', 'compute', 'analyze', 'summarize', 'total', 'compare', 'open', 'close', 'go to', 'switch to', 'navigate', 'confirm', 'cancel', 'undo', 'save', 'apply',
              ]


# Determiners for Commands
COMMAND_VERBS = ["deposit", "withdraw", "transfer", "list", 'purchase', 
                  "calculate", "check", 'pay', 'determine', 'execute', 'provide',
                   'find', 'search', 'locate', 'try', 'forget', 'undo', 'project', 'explain',
                    'describe', 'give' ]


CASUAL_ACTIONS = {
    # purchase/spend implies create + transaction
    'bought':       ('create', 'transactions'),
    'spent':        ('create', 'transactions'),
    'paid':         ('create', 'transactions'),
    'purchased':    ('create', 'transactions'),
    'grabbed':      ('create', 'transactions'),
    'picked up':    ('create', 'transactions'),
    # income implies create + income
    'received':     ('create', 'income'),
    'earned':       ('create', 'income'),
    'got paid':     ('create', 'income'),
    'deposited':    ('create', 'transactions'),
}


# ============================================
#               FILE MANAGMENT
# ============================================


# map of field names to understand the content
SEARCHABLE_FIELDS = {
    "accounts": ["account_name", "account_code", "account_number", "account_type"],
    "income": ["source", "recurrence", "classification", "net_amount", "gross_amount", "payment_method"],
    "expenses": ["name", "routing", "status", "payment", "payment_method", "due_date"],
    "transactions": ["transaction_type", "transaction_number", "transaction_classifier"],
    "budget": ["name", "frequency", "necessity"]
}

#all folder names found in the ledger
TARGET_FOLDERS = {"accounts": ['accounts'], "income": ['income'],
                                 "budget": ["spending_category"],
                                'expenses': ['monthly_bills'], "transactions": ['primary_transactions', 'double_entry']}

# ==========================================================
#               CONVERSATION ANALYSIS CONCEPTS
# ==========================================================

KNOWLEDGE = {
             "delete" : "deletion",
             "retrieve" : "retrieval",
             "analyze" : "analysis",
             "navigate" : "navigaton",
             "revise" : "revision",
             "create" : "creation",
            }


TERM_PACKAGE = {"wh_starters": WH_STARTERS, "req_starters": REQ_STARTERS, "command_verbs": COMMAND_VERBS}


ACCOUNTING_ROLES = {
    "primary": ["primary", "chief", "principal", "key", "central", "main", "first"],
    "secondary": ["secondary", "minor", "subsidary", "alternate", "double entry"],
    "receivable": ["outstanding", "due", "overdue", "owed", "deliquent", "payable"]
}

ACCOUNT_ROLES = {
    "primary": ["primary", "chief", "principal", "key", "central", "main", "first"],
    "secondary": ["secondary", "minor", "subsidiary", "alternate"],
}

BALANCE_DIRECTION = {
    "receivable": ["outstanding", "due", "owed", "overdue", "delinquent"],
    "payable": ["payable", "owing", "billed", "outstanding"],  # note: "outstanding" can honestly apply to both — direction has to come from context (whose ledger), not the word alone
}