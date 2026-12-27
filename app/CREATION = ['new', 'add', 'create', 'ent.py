# CREATION = ['new', 'add', 'create', 'enter', 'insert', 'record']

# DELETION = ['delete', 'remove', 'cut', 'erase', 'clear', 'drop', 'cancel']

# RETRIEVAL = ['view', 'see', 'get', 'show', 'display', 'list;', 'find', 'search', 'lookup', 'check', 'project']

# ANALYSIS = ['calculate', 'compute', 'analyze', 'summarize', 'total', 'compare']

# NAVIGATION = ['open', 'close', 'go', 'switch', 'navigate']

# CONFIRMATION_CONTROL = ['confirm', 'cancel', 'undo', 'save', 'apply']

# ORIENTATION = [ 'start', 'begin', 'lost', 'first', 'confused', 'guide', 'guidance',
#                             'orientation',  'getting started', 'where to start', 'not sure',
#                             'do first', 'what first', 'what to to', 'get started', 'where to start']
# MODIFICATION  = ['change', 'set', 'modify', 'adjust', 'update', 'alter', 'revise',
# 'edit', 'redo'] 

# ACCOUNTING_TERMS = ["checking", "savings", "business", 
#                     "assets", "liabilities", "equity", 
#                     "receivable", "depreciation", "supplies", 
#                     "education", "transportation", "rent", 
#                     "insurance", "prepaid", "property", 
#                     "vehicle", "expenses", "income", ]

# COLLECTION = [CREATION, DELETION, 
#               NAVIGATION, RETRIEVAL, 
#               MODIFICATION, ANALYSIS, 
#               CONFIRMATION_CONTROL, ACCOUNTING_TERMS]

# bigrams = {}
# # for content in COLLECTION:
# for i, word in enumerate(ACCOUNTING_TERMS, start = 0):
#     begin = 0
#     index = i
#     bi = [word[begin:begin+2] for begin in range(begin, len(word)-2+1)]
#     begin  +=1
#     bigrams[word] = bi

# print(bigrams)
import nltk
import spacy

phrase = "Hi there my name is Zharon."
parts = ["Hi", "there", "my", "name", "is", "Zharon"]

print(" ".join(parts))