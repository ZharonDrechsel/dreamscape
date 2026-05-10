# -*- coding: utf-8 -*-
"""
Created on Sun Nov 16 22:41:47 2025

@author: zdrec
"""



from PySide6.QtCore import QObject, Signal
from datetime import date, datetime
import spacy
import re
import nltk

## custom import
from .gui.ritualUI.syntax import Syntax
from .gui.ritualUI import context

# ________________________ REGEX Pattern Checks ____________________
ACCOUNTING_TARGETS = ['cash', 'checking', 'savings', 'business', 'investments', 
                      'supplies', 'accounts receivable', 'prepaid insurance', 
                      'prepaid rent', 'electronics', 'vehicle', 'equipment office', 
                      'property', 'equipment production', 'accumulated depreciation_electronics', 
                      'accumulated depreciation vehicle', 'accumulated depreciation equipment office', 
                      'accumulated depreciation equipment production', 'accumulated depreciation property', 
                      'operations', 'credit cards', 'accounts payable', 
                      'short term loans', 'long term loans', 'unearned fees', 
                      'taxes payable', 'wages payable', 'common stock', 
                      'retained earnings', 'net income', 'dividends', 'owners draw', 
                      'salary', 'interest', 'sales revenue', 'rent income', 
                      'capital gains', 'tax returns', 'commission and bonuses', 
                      'other', 'rent', 'grocery', 'internet', 'phone', 'insurance', 
                      'cable', 'utilities', 'maintenance and repairs', 'transportation', 
                      'education', 'medical', 'entertainment', 'property tax', 'vehicle expense', 
                      'supplies expense', 'office equipment expense', 'production equipment expense', 
                      'electronics expense', 'property expense', 'miscellaneous', 
                      'depreciation property', 'depreciation office equipment', 
                      'depreciation vehicle', 'depreciation electronics', 
                      'depreciation production equipment', 'cost of goods sold', 
                      'payroll tax', 'wages', 'advertising and marketing', 'dining', 
                      'travel', 'bank fees', 'professional fees']


POL_REQ = 'please'

WH = re.compile(r"^(who|what|where|when|why|how)\b", re.I)

REQ_YOU = re.compile(r"\b(can|could|will|would|may|might|should|shall|must)\s+you\b", re.I)

REQ_SELF = re.compile(r"\b(can|could|may|might|should|shall|must|do|would)\s+I\b", re.I)

REQ_WE = re.compile(r"\b(can|could|should|will|would|may|might|shall|must)\s+we\b", re.I)

MODAL = re.compile(r"^(can|could|will|would|may|might|should|shall|must|is)\b", re.I)



# _______________________ VOCABULARY __________________________



# Determiners for questions
WH_STARTERS = ["who","what","where","when","why","how","which","whom","whose"]

# Determiners for requests
REQ_STARTERS = ["can","could","will","would","may","might","shall","should","must",
            "do","did","is","are","was","were","have","has","had"]

# Determiners for Commands
COMMAND_VERBS = ["deposit", "withdraw", "transfer", "list", 'purchase', 
                  "calculate", "check", 'pay', 'determine', 'execute', 'provide',
                   'find', 'search', 'locate', 'try', 'forget', 'undo', 'project', 'explain',
                    'describe', 'give' ]

import string

str.maketrans('', '', string.punctuation)
MODIFICATION  = ['change', 'set', 'modify', 'adjust', 'alter', 'revise',
'edit'] 

CREATION = ['new', 'add', 'create', 'enter', 'insert', 'record']

DELETION = ['delete', 'remove', 'cut', 'erase', 'clear', 'drop', 'cancel']

RETRIEVAL = ['view', 'see', 'get', 'show', 'display', 'list;', 'find', 'search', 'lookup', 'check', 'project']

ANALYSIS = ['calculate', 'compute', 'analyze', 'summarize', 'total', 'compare']

NAVIGATION = ['open', 'close', 'go to', 'switch to', 'navigate']

CONFIRMATION_CONTROL = ['confirm', 'cancel', 'undo', 'save', 'apply']

ORIENTATION = [ 'start', 'begin', 'lost', 'first', 'confused', 'guide', 'guidance',
                            'orientation',  'getting started', 'where to start', 'not sure',
                            'do first', 'what first', 'what to to', 'get started', 'where to start']

KNOWLEDGE = {"create" : "creation",
             "delete" : "deletion",
             "retrieve" : "retrieval",
             "analyze" : "analysis",
             "navitate" : "navigaton",
             "orientation": "orientation",
             "revise" : "revision"
            }

ASPECTS = {'allocations': ['allocations', 'allocation', 'alocation', 'allocatoin', 'allocaion', 'alocatoins', 'allocatoins', 'spending', 'distribution'],
           'amount': ['total', 'balence', 'balanc', 'balances', 'balences', 'totals', 'amoont', 'amont', 'amunt', 'ammount', 'totol', 'sum' ],
           'monthly_bills': ['bills', 'bill', 'bil'],
           'double_entry_transactions': ['secondary']
           }

DEPARTMENTS_CHECKS = {
    'accounts':     ['account', 'accounts', 'acont', 'accunt', 'accont', 'balance', 'balances', 'balanse', 
                    'balence', 'balanc', 'ballance', 'ballances', 'balences', 'account balance', 
                    'accounts balance', 'incomes', 'accont number',  'accont number', 'accont name', 
                    'account code', 'assets', 'asset', 'liabilities', 'ilability', 'equities', 'equity',
                    'expense', 'income', ''],     
   
    'transactions': ['transactions', 'transaction', 'transacion', 'transactoin', 'transactoins', 
                     'transactons', 'transaction history', 'transaction record', 'transaction ledger',
                     'transaction number', 'transaction date', 'transaction amount'],     
    
    'income':       ['incomes', 'income', 'salary', 'commission', 'commissions', 'commissions and bonuses', 
                    'bonuses', 'bonus', 'comission', 'commision', 'commissoin', 'salry', 'salery', 'tax income',
                        'icncome', 'tax return', 'paycheck',  'cash in'],        
    
    'expenses':     ['expense', 'expenses', 'bill', 'bills', 'fixed expense', 'expanse', 'expens', 'expence',
                    'fixed', 'payments', 'payment', 'allocations', 'recurrence', 'due', 'overdue', 'allocation'],    
    
    'reports':      ['reports', 'overview', 'info'],       
    'goals':        ['goal', 'goals', 'plan'],       
    'allocations':  ['allocation', 'allocations', 'spending plan', 'distribution', 'funds'],   
    'settings':     ['settings'],      
    'profile':      ['profile'],      
    'system':       ['system'],   
}


DEPARTMENTS = {
    'accounting':   ['accounts', 'transactions', 'income', 'expenses',
                     'taxes', 'payroll', 'bills', 'bill', 'ledger',
                     'balance', 'balances', 'entry', 'entries'],
    'budgeting':    ['allocations', 'allocation', 'goal', 'goals',
                     'planning', 'plan', 'adjustments', 'funds',
                     'saving', 'budget', 'distribute'],
    'analytics':    ['report', 'reports', 'overview', 'summary',
                     'trends', 'trend', 'compare', 'forecast',
                     'projection', 'projections', 'analysis'],
    'library':      ['files', 'file', 'archive', 'archives',
                     'records', 'record', 'documents', 'document',
                     'history'],
    'business':     ['invoice', 'invoices', 'client', 'clients',
                     'vendor', 'vendors', 'receivable', 'payable',
                     'contract', 'contracts'],
    'system':       ['backup', 'maintenance', 'sync', 'navigate',
                     'open', 'close', 'restart'],
    'user':         ['preferences', 'preference', 'profile', 'theme',
                     'display', 'login', 'password', 'settings'],
}


# ── Target map ────────────────────────────────────────────────────
# Sub-department targets within accounting (extend for others later)
# Each key is a target. Values VOTE for that target.

TARGETS = {
    'transactions': ['transaction', 'transactions', 'entry', 'entries',
                     'ledger', 'purchase', 'deposit', 'transfer',
                     'payment', 'charge', 'expense entry', 'withdraw', ''],
    'accounts':     ['account', 'accounts', 'balance', 'balances',
                     'checking', 'savings', 'cash', 'credit'],
    'income':       ['income', 'salary', 'paycheck', 'payday',
                     'commission', 'bonus', 'revenue', 'earnings'],
    'expenses':     ['expense', 'expenses', 'bill', 'bills',
                     'subscription', 'recurring', 'fixed'],
    'allocations':  ['allocation', 'allocations', 'budget', 'funds',
                     'distribution', 'spending plan'],
    'goals':        ['goal', 'goals', 'saving', 'savings', 'target'],
    'taxes':        ['tax', 'taxes', 'withholding', 'returns'],
    'payroll':      ['payroll', 'wages', 'wage', 'salary expense'],
}


# ── Anchor words ──────────────────────────────────────────────────
# If present, these lock the target immediately — no voting needed.
# Key = anchor word, value = target it locks.

ANCHORS = {
    'transaction':  'transactions',
    'transactions': 'transactions',
    'invoice':      'business',
    'payroll':      'payroll',
    'allocation':   'allocations',
    'allocations':  'allocations',
    'budget':       'allocations',
}



single_numeric_recepient = ['account', 'accounts']

multiple_field = ['bill', 'bills', 'income', 'incomes', 'transaction', 'transactions', 'allocation', 'allocations', 'goal']

ACCESS_KEYS = {
    "secure": {
        "department": ["accounts"]
    },
    "non_numerice": {"targets": ['name', 'date', 'type', 'class', 'classification', 'description', 'account', 'title']
                     },
    "open_access": {
        "recipients": ["expenses", "budget", "income", "incomes",
                       "transaction", "transactions",
                       "allocation", "allocations", "goal"]
    }
}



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



class Interpreter(QObject):

    '''
        Data class serves as an account based data stream to manage and inialize data flow across the application.
        It serves as a cetranized flow for notifications, info updates, and data managemnt across the application.
        
        
    '''
   
    active = Signal(bool)
    request = Signal(dict)    


    def __init__(self, interaction: str,path:str = None, syntax = None,  data_stream = None):
        """
        Parameters
        ---------
        ledger : class
            Ledger class instance for transaction and account management
        Attributes
        --------
            self.file_manager : class
                ledger class instance for transaction and account management
            self.skyline : class
                skyline class instance for header and notification managemnt
        """
        super().__init__()
        self.utterance = interaction
        self.data_stream = data_stream if data_stream else None
        self.syntax_analyzer = Syntax(self.utterance)
        self._nlp = self.syntax_analyzer._nlp

        
        self.morphology = None
        self.confidence = None

        self.context = {}
        self.semantics = {}
        
        self.expression = None
        self.intention = None
    
        self.syntax = {"objective" : None, "modal" : False,  "verb_phrase" : [],  
                       "nount_phrase" : [], "parts" : [], 'pos' : []}
        
        # if 'syntax' not in self.context:
        #     self.context['syntax'] = self.syntax
        # if 'expressions' not in self.context:
        #     self.context['expressions'] = self.expression

        self.analyze_transformation()
                

    def translate(self, tracker_id = 0):
        print()
        print("ENTERING INTERPRETATION MODEL")
        print("-----------------------------")
        print()
        
        analyzer = Syntax(self.utterance)
        objective, transformation = self.analyze_transformation(extension = analyzer, mode = 'complex')
        self.syntax['objective'] = objective
        print(f"Utterance ID -- {tracker_id} Objective: {objective}")
        
        tokens = analyzer.get_parts(self.utterance)
        inflections = self.get_freqs()
        pos = nltk.pos_tag(tokens)
       
        print("Parts of Speech")
        print("---------------")
        print(inflections)
        for item in pos:
            print(f"{item[0]} -- {item[1]}")
    
        self.syntax['pos'] = pos
        self.syntax['parts'] = tokens

        self.collect_elements(freqs=inflections)
        for term in inflections.keys():
            self.create_library(term)
        
        print("Bulding contextual library....")
        print()
        print(self.context)
        
        command = self._extract_role(tokens)

        print("INHERITANCE")
        print("-----------")
        print()

        system = context.internalize(
            tokens,
            self.context,
            cycles = 3,
            utterance_id = tracker_id
        )

        print(F"Routing -- {type(system)}")
        print("-------------------------")
        print()
        
        for key, value in system.items():
            print(f"{key} -- {value}")
        
        print()
        print("-SOCIAL INHERITANCE")
        print("-------------------")
        
        social = context.conversational_context(
            sentence_parts=tokens,
            files = self.context,
            cycles = 3,
            utterance_id= tracker_id
        )

        print(f"Soocial Context -- {type(social)} ")
        print("----------------------------------")
        print()
        
        for key, value in social.items():
            print(f"{key} -- {value}")

        print()
        print("Applyinig context")
        print("-----------------")
        print()



        key = next(iter(social))
        access = next(iter(system))
        
        system[access]['command'] = command if command else None
        system[access]['mode'] = KNOWLEDGE[command] if command else None

        social[key]['objective'] = objective

        if not social[key]['intent']:
            social[key]['intent'] = self.intention
        if not social[key]['topic']:
            social[key]['topic'] = system[access]['target'] if system[access]['target'] else  'support'
        if not system[access]['command']:
            for item , pos in inflections.items():
                if pos[1] in ['VB', 'VBP'] and pos[0] not in REQ_STARTERS:
                    system[access]['command'] = pos[0]
                    break

        self.semantics['target'] = system['target'] if 'target' in system else None
        self.semantics['department'] = system['department'] if 'department' in system else None
        self.semantics['receiver'] = system['receiver'] if 'receiver' in system else None
        self.process_extra_data()
        return system, social


    def check_interoggative(self, phrase, pos = None):
        """
        Classifies interrogatives into 'question' (wh-) or 'request' (modal).
        Returns: 'question', 'request', or None
        """
        parts = self.syntax_analyzer.get_parts(phrase)
        if parts[0].lower() == 'please':
            if parts[1] in COMMAND_VERBS:
                return 'request'
            elif pos:
                if pos.lower() == 'verb':
                    return 'request'
       
        phrase = phrase.strip() 
        if WH.match(phrase) and REQ_SELF.search(phrase):
            print("found wh starter")
            self.intention = 'guidance'
            return 'question'
        if REQ_YOU.search(phrase): 
            print("fount REQ_YOU starter")
            self.intention = 'operations'
            return "request" 
        if REQ_SELF.search(phrase): 
            print("found REQ_SELF stertter")
            self.intention = 'confirmations'
            self.syntax['modal'] = True
            return "question" 
        if REQ_WE.search(phrase):
            print("found REQ_ME starter") 
            self.intention = 'confirmations'
            return "question" 
        if WH.match(phrase): 
            print("found WH starter")
            self.intention = 'information'
            return "information" 
        if MODAL.search(phrase): 
            print("the phrase is a modal question")
            self.intention = 'modal'
            self.syntax['modal'] = True
            return "question"

        return None

    def analyze_transformation(self, extension = None, mode = None):
        """
        Sentence Analysis for purpose statement or 'objective'. 
        This method determines objective through syntax conditions
        Set self.objective: 'question', 'request', 'statement', 'exclamative', or 'command'
        """
        sentence = self.utterance.lower()
        sentence = sentence.strip()
        transformation = None
        print()
        print("--PROCESSING OBJECTIVE--")
        print()
        if sentence.endswith("?"):
            transformation = self.check_interoggative(sentence)
            if transformation in ['request', 'help_request', 'choice_request', 'personal_request', 'system_request']:
                self.syntax["objective"] = StatementObjective.REQUEST
            elif transformation == 'question':
                self.syntax["objective"] = StatementObjective.QUESTION
            else:
                self.syntax["objective"] = StatementObjective.QUESTION 
        else:
            # No question mark - need to analyze structure
            print("The sentence is NOT a question")
            extracted = self.syntax_analyzer.get_complex_structure(sentence)
            print(f"reestructured -- {extracted}")
            check_sentence = extracted if extracted else sentence
            transformation = self.syntax_analyzer.analyze_syntax(check_sentence)
            
            ## Assign self.objecitve state
            if transformation == 'polite_request':
                print("the complex structrure is a Request")
                self.syntax["objective"] = StatementObjective.REQUEST
                self.intention = "operations"
            elif transformation == 'interrogative':
                print("The complex structure is a question")
                transformation = self.check_interoggative(check_sentence)
                if transformation:
                    if transformation == 'question':
                        self.syntax["objective"] = StatementObjective.QUESTION
                        self.intention = "information"
                    elif transformation in ['request', 'help_request', 'choice_request', 'personal_request', 'system_request']:
                        print("The pattern is identified as a request")
                        self.syntax["objective"] = StatementObjective.REQUEST
                        self.intention = "confirmations"
                    else:
                        print("The pattern was undetermined and set to request")
                        self.syntax["objective"] = StatementObjective.REQUEST
                        self.intention = "guidance"
            elif transformation == 'exclamative':
                print("The pattern is identified as a decliration")
                self.syntax["objective"] = StatementObjective.DECLARATION
                self.intention = "acknowledgements"
            elif transformation == 'imperative':
                print("the pattern is identified as a command ")
                self.syntax["objective"] = StatementObjective.COMMAND
                self.intentions = "operations"
            else:
                print("the pattern is identified as a statemen")
                self.syntax["objective"] = StatementObjective.STATEMENT
                self.intention = "acknowledgement"
    
        print(f"Sentance objected set to {self.syntax["objective"]}")
        print("Finalized Objective...........")
        return self.syntax['objective'], transformation

    def verify_numeric(self, token):
            print()
            print(f" Source:  {self}     method: verify_numeric data process check")
            print("Checking for numeric data.....")
            print(token)
            try:
                print(f"attempting float for token : {token}")
                float(token)
                return True
            except ValueError:
                print("now numeric value found")
                print( f"Unable to process the information package..")
                return False
                

        # try:
        #     objective = self.syntax['objective']
        # except KeyError:
        #     print("Key Error -- 'objective' -- not found in syntax.")
        #     logging.error("Error processing command.", exc_info=True)
        #     self.data_stream.display_message("Sorry, I couldn't understand that, could you repeat your request please?")
        #     return


    # def interpret_message(self):
    #     # self.interpret_intent()

    #     if self.utterance:
    #         expression_parts = nltk.word_tokenize(self.utterance)
    #         expressions = nltk.pos_tag(expression_parts) 
    #         self.expression = expressions
    #         self.syntax['expressions'] = expressions



    def collect_elements(self, freqs:dict):
        nums = []
        dates= []
        inflections = freqs
        
        for term in inflections.keys():
            float_verification = self.verify_numeric(term)
            if float_verification:
                nums.append(term)
        self.context['float_value'] = nums

        for term in inflections.keys():
            date_verification = self.check_for_date(term)
            if date_verification:
                dates.append(term)
        self.context['date'] = dates
             
        
        deps = self.syntax_analyzer.get_dependencies(self.utterance)
        if 'dependencies' not in self.context:
            self.context['dependencies'] = deps




    def process_extra_data(self):
        processed = []
        unprocessed = []

        if self.utterance:
            parts = self.syntax_analyzer.get_parts(self.utterance)
            for term in parts:
                if term == self.semantics["target"] or term == self.semantics["receiver"]:
                    processed.append(term)
                for values in self.context.values():
                    if term in values and term not in processed:
                        processed.append(term)
                if term not in processed:
                    unprocessed.append(term)

        self.context['context'] = unprocessed
        print("processed extra terms........")




    # def direct(self):
    #     """
    #     Objective-aware dispatcher.
    #     Sets self.department, self.target, self.role then hands off
    #     to the appropriate route_* method.
    #     """
    #     print(f"\n[direct] objective={self.syntax["objective"]}  utterance='{self.utterance}'")

    #     if self.syntax["objective"] is StatementObjective.COMMAND:
    #         self.route_command()
    #         self.process_extra_data()
        
    #     # elif self.objective is StatementObjective.REQUEST:
    #     #     self.route_request()          # stub — developed next

    #     # elif self.objective is StatementObjective.QUESTION:
    #     #     self.route_question()         # stub — developed next

    #     # elif self.objective is StatementObjective.STATEMENT:
    #     #     self.route_statement()        # stub — developed next

    #     else:
    #         # DECLARATION or unknown — log and no-op for now
    #         print(f"[direct] unhandled objective: {self.syntax["objective"]}")

    #     print(f"[direct] → department={self.semantics["receiver"]}  "
    #         f"target={self.semantics["target"]}  role={self.semantics["role"]}")

    
    
    #     # self.process_extra_data()
    # def route_command(self):
    #     """
    #     Handles COMMAND objective.
    #     1. Extract role from action verb
    #     2. Anchor check — locks target immediately if anchor word present
    #     3. Weighted term frequency fallback if no anchor
    #     4. Derive department from winning target
    #     """
    #     parts = self.syntax_analyzer.get_parts(self.utterance.lower())

    #     # ── 1. Extract role ───────────────────────────────────────────
    #     self.semantics["role"] = self._extract_role(parts)
                     
    #     result = context.internalize(parts, info = self.context)
        

    #     self.semantics["target"]   = result['target']
    #     self.semantics["receiver"] = result['department']
    #     self.semantics["intent"] = f"{self.semantics['role']}_{self.semantics["target"]}"
    #     self.confidence = result['confidence']
    #     print(f": {self.semantics["target"] }    receiver:  {self.semantics["receiver"] }    confidence:  {self.confidence}")



    # def route_request(self):
    #     """
    #     Handles REQUEST objective.
    #     Stub — identifies implied action and target,
    #     flags any missing required fields for follow-up.
    #     """
    #     parts = self.syntax_analyzer.get_parts(self.utterance.lower())
    #     self.role = self._extract_role(parts)
    #     self.target = self._weight_target(parts)
    #     self.department = self._resolve_department(self.target)
    #     # To check required fields, set self.pending_fields = [...]


    # def route_question(self):
    #     """
    #     Handles QUESTION objective.
    #     Stub — identifies query target and aspect,
    #     will later query data and compose response.
    #     """
    #     print("[route_question] stub — not yet implemented")
    #     parts = self.syntax_analyzer.get_parts(self.utterance.lower())
    #     self.target = self._weight_target(parts)
    #     self.department = self._resolve_department(self.target)
    #     self.role = 'retrieve'
    #     #: identify question aspect (amount? date? name?)
    #     #       query data_stream, compose natural language response


    # def route_statement(self):
    #     """
    #     Handles STATEMENT objective.
    #     Stub — detects implied action from casual verbs,
    #     prompts user toward a command if actionable.
    #     """
    #     print("[route_statement] stub — not yet implemented")
    #     parts = self.syntax_analyzer.get_parts(self.utterance.lower())

    #     # Check casual action map first
    #     for word in parts:
    #         if word in CASUAL_ACTIONS:
    #             implied_role, implied_target = CASUAL_ACTIONS[word]
    #             self.role = implied_role
    #             self.target = implied_target
    #             self.department = self._resolve_department(implied_target)
    #             print(f"[route_statement] casual action '{word}' → "
    #                 f"role={self.role} target={self.target}")
    #             #  prompt user — "Want me to record that?"
    #             return



        # No actionable signal found — purely conversational
        # self.role = None
        # self.target = None
        # self.receiver = None

    def _extract_role(self, parts):
        """
        Scans parts for action verbs and returns normalized role.
        Checks casual actions first, then your existing verb lists.
        """
        for word in parts:
            if word in CASUAL_ACTIONS:
                return CASUAL_ACTIONS[word][0]
            if word in ORIENTATION:
                return 'orientation'
            if word in MODIFICATION:
                return 'revise'
            if word in CREATION:
                return 'create'
            if word in DELETION:
                return 'remove'
            if word in RETRIEVAL:
                return 'retrieve'
            if word in ANALYSIS:
                return 'analyze'
            if word in NAVIGATION:
                return 'navigate'
            if word in CONFIRMATION_CONTROL:
                return 'confirm'
        return None

    def get_freqs(self):
        doc = self._nlp(self.utterance)
        freqs = {}
        for i, token in enumerate(doc, start = 0):
            if token not in freqs:
                freqs[token.text] = (token.pos_, 0)
        return freqs

    def interpret_intent(self):
        if self.semantics["intent"]:
            if self.semantics["intent"] in MODIFICATION:
                self.semantics["intent"]= 'update'


    def check_for_date(self, word):
        print()
        print("Evaluation for date entry......")
        date_formats = ['%Y-%m-%d',
                        '%m/%d/%Y',
                        '%B %d',
                        '%b %d',
                        '%m/%d/%y',
                        '%m-%d-%Y'
                        ]


        for fmt in date_formats:
            try:
                datetime.strptime(word, fmt)
                return True
            except ValueError:
                print("no date item found")
        return False



    def create_library(self, word):
    
        """
        String processing for labels, names, codes or any defining informaton.
        This function extracts meaning from the ledger by matching data
        folders and identifying information.  
        """

        
        # map of field names to understand the content
        SEARCHABLE_FIELDS = {
            "accounts": ["account_name", "account_code", "account_number", "account_type"],
            "income": ["source", "recurrence", "classification", "net_amount", "gross_amount", "payment_method"],
            "allocations": ["name", "frequency", "necessity"],
            "expenses": ["name", "recurrence", "routing", "status", "payment", "payment_method", "due_date"],
            "transactions": ["transaction_type", "transaction_number", "transaction_classifier", "description"],
        }
        
        #all folder names found in the ledger
        target_folders = {"accounts": ['accounts' ], "income": ['income'],
                                    "allocations": ['allocations'],
                                     'expenses': ['monthly_bills'], "transactions": ['primary_transactions', 'double_entry']}
        



        for folder, field in SEARCHABLE_FIELDS.items():
            folder_files = None
            if folder == 'allocations':
                folder_files =  getattr(self.data_stream.file_manager.file_cabinet, "budget_folder") if self.data_stream else None
            else:

                print(repr(self.data_stream))
                folder_files = getattr(self.data_stream.file_manager.file_cabinet, f"{folder}_folder") if self.data_stream else None

            if folder_files:

                target_fields = SEARCHABLE_FIELDS.get(folder, [])
                folder_names = target_folders.get(folder, [])
                
                for field in target_fields:
                    for folder_name in folder_names:
                        folder = folder_files[folder_name]
                        values = [item.get(field) if isinstance(item, dict) else getattr(item, field) for item in folder]
                        values = [v for v in values if isinstance(v, str)]
                        self.match_targets(values, word, field, folder)
                


    def match_targets(self, data, token, field, folder):
        standardized = {}
        
        if field not in self.context:
            self.context[field] = []
        for name in data:
            if isinstance(name, str):
                clean = name.replace("_", " ").lower().strip()
                standardized[name] = clean  # map clean user input -> original field name
                if token.lower() == clean:
                    if name not in self.context[field]:
                        self.context[field].append(name)
        return




    # def interperet_social_intent(self, sentence):
    #     device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    #     tokenizer = DistilBertTokenizer.from_pretrained("intent_model")
    #     model = DistilBertForSequenceClassification.from_pretrained("intent_model")
    #     model.to(device)

    #     result = self.predict(sentence, model, tokenizer, device)
    #     print(f"\n'{sentence}'")
    #     print(f"  intent: {result['intent']}  confidence: {result['confidence']:.2f}")
    #     return result


    # def predict(self, text, model, tokenizer, device):
    #     print(f"Source -- {self} method -- predict")
    #     print("Evaluating ai modle for ")
    #     INTENTS = ['request', 'ask', 'inquire', 'inform', 
    #             'complain', 'greet', 'confirm', 'explain', 'invite']

    #     label2id = {label: i for i, label in enumerate(INTENTS)}
    #     id2label = {i: label for label, i in label2id.items()}    
    #     MAX_LEN      = 64
    #     model.eval()
    #     encoding = tokenizer(
    #         text,
    #         truncation=True,
    #         padding=True,
    #         max_length=MAX_LEN,
    #         return_tensors='pt'
    #     ).to(device)

    #     with torch.no_grad():
    #         outputs = model(**encoding)
    #         probs   = torch.softmax(outputs.logits, dim=1).cpu().numpy()[0]
    #         pred_id = np.argmax(probs)

    #     return {
    #         'intent':     id2label[pred_id],
    #         'confidence': float(probs[pred_id]),
    #         'all_probs':  {id2label[i]: float(p) for i, p in enumerate(probs)}
    #     }


from enum import Enum 
class StatementObjective(Enum): 
    COMMAND = "command" 
    REQUEST = "request" 
    QUESTION = "question"
    STATEMENT = "statement"
    DECLARATION = "declaration"


