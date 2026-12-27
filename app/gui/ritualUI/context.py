# -*- coding: utf-8 -*-
"""
resolver.py

Routing resolver based on genetic inheritance traversal architecture.
Parallel to check_emotional_inheritance but deterministic —
selection by weight rather than random choice.

Populations  →  departments
Gene pools   →  top-level targets per department
Lineage maps →  target dicts (term lists per target)
Migration    →  cross-department inheritance
"""

# from . import language_library as lib
# from . import language_library 
import logging



logging.basicConfig(
    filename='context_module.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


TRIGRAMS = { "transactions":    ["tra", "ran", "ans", "nsa", "sac", "act", "cti", "tio", "ion", "ons"],
             "accounts" :       ["acc", "cco", "cou", "oun", "unt"],
             "allocations" :    ["all", "llo", "loc", "oca", "cat", "ati", "tio", "ion", "ons"],
             "budgeting" :      ["bud", "udg", "dge", "get", "eti", "tin", "ing"],
             "system" :         ["sys", "yst", "ste", "tem"],
             "income" :         ["inc", "nco", "com", "ome"],
             "expenses" :       ["exp", "xpe", "pen", "ens", "nse", "ses"], 
             "analytics" :      ["ana", "nal", "aly", "lyt", "tic", "ics"],
             "planning" :       ["pla", "lan", "ann", "nni", "nin", "ing"]}






ACCOUNTS  = {"cash" : ["cash", "cas", "cassh", "cashh"],
             "checking" : ["checking", "checkings", "checkig", "checkin", "chacking", "choking", 
                           "chking", "cheking", "checing" ],
            "savings"   :   ["savings", "saving", "savin", "savving", "saaving", "savinngS", "savinng", "savingg"],
        }


SEARCHABLE_FIELDS = {
    "accounting": { "accounts": ["account_name", "account_code", "account_number", "account_type", "transaction_type"], 
                    "transactions": ["transaction_type", "transaction_number", "transaction_classifier", "account_type", "account_name"],
                    "income": ["source", "recurrence"],
                    "expenses": ["name", "routing", "status"]},
    "budgeting" : {
                    "allocations": ["name", "frequency", "necessity", "category"],
                    "spending_category": ["category", "account_name", "name"]},
    }

# ─────────────────────────────────────────────────────────────────
#  GENE POOLS  —  top level targets per department
#  parallel to happy_gene_pool, sad_gene_pool etc.
# ─────────────────────────────────────────────────────────────────

accounting_gene_pool = ['transactions', 'accounts', 'income', 
                        'expenses', 'taxes', 'payroll', 'bills']

budgeting_gene_pool  = ['spending_category', 'allocations', 'goals', 'planning', 
                        'adjustments', 'funds']

analytics_gene_pool  = ['reports', 'overview', 'forecast', 
                        'trends', 'summary']

library_gene_pool    = ['files', 'archive', 'records', 'history']

business_gene_pool   = ['invoices', 'clients', 'vendors', 
                        'receivable', 'payable', 'contracts']

system_gene_pool     = ['backup', 'maintenance', 'sync', 'navigation']

user_gene_pool       = ['preferences', 'profile', 'theme', 
                        'display', 'login']


# ─────────────────────────────────────────────────────────────────
#  POPULATION DICTS  —  target: [terms that resolve to it]
#  parallel to happy_population, sad_population etc.
#  Values in one population can be keys in another (migration)
# ─────────────────────────────────────────────────────────────────

SEQUENCES = ["create a purchase transaction for groceries 400.00 05/24/2025",
             "create a new transaction for a grocery purchase for 100.20",
             "create a transaction for a rent payment in the amount of 100.34 dollars on 04/22/2025",
             ]

trasaction_vers = ['create', 'revise', 'delete', 'retriev']


accounting_population = {
    'transactions': ['transaction', 'transactions', 'entry', 'entries', 'purchase', 'deposit', 'withdrawal', 
                      'transfer', 'charge', 'ledger', 'record', 'journal', 'transfer', 'payment', 'misellaneeous', 
                    'history', 'primary', 'seperate', 'secondary', 'double entry', 'miscellaneous', 'transreered', 'misc', 'missellaneous', 
                    'purchased', 'bought', 'paid', 'withdrew', 'withdraw', 'desposited', 'despositing', 'transfered', 'trensferred', 'transfer'],   
    'accounts':     ['account', 'accounts', 'balance', 'balances', 'account balance',
                    'credit', 'account code', 'account type', 'receivable', 'receivables'
                     'asset', 'liability', 'equity', 'income account', 'expense account',
                     'income accounts', 'expense accounts', 'code', 'retained'],
    'income':       ['income', 'salary', 'gross', 'net', 'paycheck', 'payday', 'incomes', 'source', 'recurring', 'recurrrence',
                     'commission', 'bonus', 'revenue', 'earnings', 'status', 'projected', 
                     'wage', 'compensation', 'direct deposit', 'balance', 'wages', 'money',
                      'paycheck', 'sourece', 'tax returns', 'capital gains', 'rent income'],
    'expenses':     ['expense', 'expenses', 'bill', 'bills', 'spending', 'owed', 
                     'subscription', 'fixed', 'overhead', 'variable',  'owe', 'outstanding', 
                     'rent', 'utilities', 'insurance', 'maintenance', 'status', 'overcharge', 
                      'due', 'payment', 'charge', 'paid', 'deliquent', 'due date',  ],
    'taxes':        ['tax', 'taxes', 'withholding', 'returns',
                     'payable', 'filing', 'deduction', 'payment', 'owed'],
    'payroll':      ['payroll', 'wages', 'wage', 'salary expense',
                     'employee', 'staff', 'compensation expense'],
    'bills':        ['bill', 'bills', 'due', 'overdue', 'monthly',
                     'subscription', 'recurring payment'],
}

budgeting_population = {
    'spending_category': ['envelopes', 'envelope', 'spending', 'category', 'categories', 'named', 'frequency', 'limit', 
                          'spending category', 'spending categories', 'budget category', 'budget categories', 'expense category', 'expense categories'],
    'allocations':  [ 'allocation', 'allocations', 'budget', 'distribute', 'distributed', 
                     'funds', 'assigned', 'variable', 'allocated', 'categories',
                     'expenses', 'expenditure', 'expenditures', 'habits', ],      
    'goals':        ['goal', 'goals', 'saving', 'savings', 'target',
                     'milestone', 'plan', 'objective', 'fund', 'future'],
    'planning':     ['plan', 'planning', 'forecast', 'project',
                     'estimate', 'strategy', 'roadmap', 'strategies', 'future' ''],

    'funds':        ['fund', 'funds', 'pool', 'reserve', 'set aside', 'spending', 'habits'
                     'earmark', "allocated", 'availible', 'spending cash', 'availibile funds'],
}

analytics_population = {
    'reports':      ['report', 'reports', 'summary', 'overview',
                     'statement', 'breakdown', 'detail'],
    'overview':     ['overview', 'snapshot', 'dashboard', 'at a glance',
                     'summary', 'totals'],
    'forecast':     ['forecast', 'projection', 'predict', 'estimate',
                     'project', 'future', 'next month', 'upcoming'],
    'trends':       ['trend', 'trends', 'pattern', 'over time',
                     'history', 'compare', 'vs', 'versus', 'change'],
    'summary':      ['summary', 'summarize', 'total', 'totals',
                     'overall', 'combined', 'all'],
}

library_population = {
    'files':        ['file', 'files', 'document', 'documents',
                     'attachment', 'upload', 'import', 'export'],
    'archive':      ['archive', 'archived', 'old', 'past',
                     'previous', 'stored', 'historical'],
    'records':      ['record', 'records', 'log', 'logs',
                     'entry', 'entries', 'data'],
    'history':      ['history', 'past', 'previous', 'prior',
                     'last', 'recent', 'earlier'],
}

business_population = {
    'invoices':     ['invoice', 'invoices', 'bill', 'billing',
                     'charge', 'quote', 'estimate'],
    'clients':      ['client', 'clients', 'customer', 'customers',
                     'buyer', 'account'],
    'vendors':      ['vendor', 'vendors', 'supplier', 'suppliers',
                     'contractor', 'provider'],
    'receivable':   ['receivable', 'owed to me', 'outstanding',
                     'accounts receivable', 'collect', 'invoice due'],
    'payable':      ['payable', 'owed', 'accounts payable',
                     'vendor payment', 'contractor payment'],
    'contracts':    ['contract', 'contracts', 'agreement', 'agreements',
                     'terms', 'scope'],
}

system_population = {
    'navigation':   ['open', 'close', 'switch', 'navigate', 'forward', 'around',
                     'launch', 'back', 'home', 'find', 'tabs',  'page', 'pages',
                     'get back','take me to', 'go to', 'where i starte' ],
    'backup':       ['backup', 'back up', 'save data', 'export data', 'logging',
                     'sync', 'restore', 'files', 'backup files', 'file storage'],
    'maintenance':  ['maintenance', 'repair', 'fix', 'reset',
                     'restart', 'refresh', 'rebuild', 'access', 'corrupted'],
    'sync':         ['sync', 'synchronize', 'refresh',
                     'pull', 'push'],
    'operations':   ['operation', 'operations', 'access', 'system', 'configurations', 'logging', 'load', 'loading']
}

user_population = {
    'preferences':  ['preference', 'preferences', 'setting', 'settings',
                     'option', 'options', 'configure', 'configuration'],
    'profile':      ['profile', 'account info', 'my info',
                     'personal', 'about me', 'user info'],
    'theme':        ['theme', 'appearance', 'color', 'dark mode',
                     'light mode', 'display', 'font', 'style'],
    'login':        ['login', 'log in', 'sign in', 'password',
                     'username', 'credentials', 'authentication'],
}


# ─────────────────────────────────────────────────────────────────
#  ANCHOR WORDS  —  lock target immediately, no traversal needed
#  parallel to dominant genes that express without drift
# ─────────────────────────────────────────────────────────────────

ANCHORS = {
    'transactions': ('transactions', 'accounting'),
    'transaction':  ('transactions', 'accounting'),
    'invoice':      ('invoices', 'business'),
    'payroll':      ('payroll', 'accounting'),
    'allocations':  ('allocations', 'budgeting'),
    'allocated':    ('allocations', 'budgeting'),
    'category':     ('spending_category', 'budgeting'),
    'envelope':     ('spending_category', 'budgeting'),
    'accounts':     ('accounts', 'accounting'),
    'balances':     ('accounts', 'accounting')
}


# ─────────────────────────────────────────────────────────────────
#  MAP STRUCTURE  —  parallel to wave_map and population_map
# ─────────────────────────────────────────────────────────────────

departments = ['accounting', 'budgeting', 'analytics', 
               'library', 'business', 'system', 'user']

lineage_map = [accounting_population, budgeting_population, 
               analytics_population, library_population,
               business_population, system_population, 
               user_population]

keys_map = [accounting_gene_pool, budgeting_gene_pool, 
            analytics_gene_pool, library_gene_pool,
            business_gene_pool, system_gene_pool, 
            user_gene_pool]

# (department_name, population_dict)  — parallel to wave_map
wave_map = list(zip(departments, lineage_map))

# (department_name, gene_pool)  — parallel to population_map
population_map = list(zip(departments, keys_map))



# ─────────────────────────────────────────────────────────────────
#  SOCIAL QUES  —  topic: [terms related to system subject areas]
#  includes GUIDANCE, SUPPORT, ACKNOWLEDGE, CONVERSE  (experimental)
#  Values in one population can be keys in another (migration)
# ─────────────────────────────────────────────────────────────────


GUIDANCE = {"orientation" : [ 'start', 'begin', 'started', 'lost', 'first', 'confused', 'guide', 'guidance',
                            'orientation',  'getting started', 'not sure',
                            'do first', 'what first', 'what to to', 'get started', 'where to start'],

           "navigation" : 
                        ['navigate', 'naviagtion', 'pages', 'around', 'access',
                            'lost', 'directions', 'move', 'page', 'room', 'find', 'tabs'],
                            
            'support' :       
                        ['support', 'help', 'stuck', 'assist', 'problems', 'problem', 'assist',
                            'assistance', 'lost', 'fix', 'fixed', 'configure',
                            'system', 'provide', 'provide support', "isn't working", 'not working']}

OPERATIONS  = { "service" : ['create', 'retrieve', 'update', 'delete', 'analyze', 'navigate', 'confirm', 'cancel', 'undo', 'save', 'apply',
                            'bought', 'spent', 'paid', 'purchased', 'grabbed', 'picked up', 'received', 'earned', 'deposited''got paid', 'received', 'earned', 'got paid', 'deposited',
                            'calculate', 'compute', 'analyze', 'summarize', 'total', 'compare', 'open', 'close', 'go to', 'switch to', 'navigate', 'confirm', 'cancel', 'undo', 'save', 'apply'],
                "finance" : ["finance", "money", "cash", "funds", "budget", "spending", "expenses", "income", "accounts", "transactions", "bills", "payroll", "taxes"]}


ACKNOWLDGEMENTS =    { "general": [
        "tired", "exhausted", "cold", "hot", "snow", "rain",
        "weather", "windy", "sunny", "storm", "day", "today",
        "yesterday", "weekend", "morning", "night", "busy",
        "slow", "long day", "work was", "i feel", "i'm feeling"
    ]}
CONTEXT_CATEGORIES = {


    "hardship": [
        "broke", "struggling", "struggle", "homeless", "fired", "unemployed", "unemployment", "homoelessness", "struggled", "homeless", "abandoned",
        "late", "unfortunate", "lost", "tribulations", "overwhelmed", "rejected", "rejection", "rejections", "broken","deny", "begger", "begging", 
        "denied", "denial", "disabled", "disability", "disabilities", "dyslexic", "crippled", "cripple", "failed", "failure", "failing", "fail", 
        "injured", "injury", "inuries", "poverty", "jobless", "cheating", "cheated", "cheat", "hard", "hardship", "hardships", "difficulties", "tougled", 
        "troubles", "troubling", "forclosure", "forclose", "forclosed", "constrained", "restrctions", "restricted"],

    "amusement": [
        "lol", "lmao", "amused", "amusing", "funny", "enjoy", "enjoyment", "enjoying", "music", "movie", "movies", "games", "game", "movie",
        "song", "sing", "singing", "concert", "show", "theatre", "theatrical", "show", "park", "sport", "play", "sports", "playing", "outdoors", 
        "festival", "festivities", "festivals", "joke", "joking", "jokes", "kidding", "tv", "t.v.", "t.v", "television", "hiking", "hike", "bike", 
        "biking", "outdoors", "camping", "camp", "biked", "hiked", "camped", "rafting", "raft", "travel", "traveling", "traveled", "explore",
        "shop", "shopping", "sledding", "played"],


    "expectation": [
        "anticpate", "expect", "await", "relish", "eager", "wait", "waiting", "waited", "expected", "anticipated", "anticipating", "expecting",
        "awaiting", "eagerness", "eagerly", "expectancy", "outlook", "suspense", "proposition", "desire"]

}

# GUIDANCE = { 
#     "orientation" : {"intro":   
#                         [ 'start', 'begin', 'lost', 'first', 'confused', 'guide', 'guidance',
#                             'orientation',  'getting started', 'where to start', 'not sure',
#                             'do first', 'what first', 'what to to', 'get started', 'where to start'],

#                     "navigation" :
#                         ['navigate', 'naviagtion', 'pages', 'where', 'around', 'pages', 'access',
#                             'lost', 'directions', 'move', 'page', 'room', 'find', 'tabs',
#                             'change sections','get to', 'navigate to', 'switch pages', 'find my way', "where do I"]},

#     'support' :    {"system" :        
#                         ['support', 'help', 'stuck', 'assist', 'problems', 'problem', 'assist',
#                             'assistance', 'lost', 'fix', 'fixed', 'configure',
#                             'system', 'provide', 'provide support', "isn't working", 'not working']}
# }



INFORMATON = { "emperical" : {"general" :
                                   ['was', 'that', 'on', 'to', 'from', 'me', 
                                    'for', 'is', 'if', 'a', 'in', 'is', 'there', 'does', 'any', 'an', 'some', 'be', 'it'] } }


# ['navigate', 'around', 'pages', 'access', 'find', 'navigation', 'tabs',  'page', 'get back', 'where I started']

# ACKNOWLEDGE = {
# #     "information" :     ['is', 'was', 'am', 'are', 'know', 'is being', 'was being']
# # }
# ANSWER = { "confirm" : ['comfirm', 'confirmation', 'validate', 'verify', 'afirm', 'establish'],
#         "respond" : ['respond']}


CONTEXT_MAP = {"guidance": GUIDANCE, "information": CONTEXT_CATEGORIES}
# SOCIAL_RESPONSES = ['guidance', 'answer']
# RESONSES =[GUIDANCE, answer]
# CONTEXT_MAP = list(zip(SOCIAL_RESPONSES, RESONSES ))
data = {'context': [], 'social_context': [], 'vocab': []}


EXPRESSIONS = {
    "greet" :       ['welcome', 'hi' , 'hello', 'hey', 'hiya', 'howdy', 'hola',  'hey there', "what's up",
                     'good morning', 'top of the morning'], 
    "dismiss" :     ['bye', 'goodbye', 'seeya', 'later', 'farewell', 'goodnight', 'adios',  'good night', 
                     'see ya', 'bye bye', 'good bye', 'til next time']
}
# ─────────────────────────────────────────────────────────────────
#  CORE TRAVERSAL
#  parallel to check_emotional_inheritance
#  deterministic: selects by weight, not random choice
# ─────────────────────────────────────────────────────────────────




def check_routing_inheritance(term, population_dict, resolution_log,
                               parts, depth=0, max_depth=5,
                               genes=None, alleles=None,
                               migrations=None, migration_event=False,
                               mode = None, content = None):
    """
    Routing resolver using genetic inheritance traversal.
    Recursively resolves a term to its target through population dicts.

    Parameters
    ----------
    term            : str   — the term to resolve (word from utterance)
    population_dict : dict  — current dept population being searched
    resolution_log  : dict  — running log of resolution path
    depth           : int   — current recursion depth
    max_depth       : int   — recursion limit (default 5)
    genes           : list  — resolved keys found so far (dominant path)
    alleles         : list  — candidate values selected at each step
    migrations      : list  — cross-department resolution events
    migration_event : bool  — whether cross-dept search is active

    Returns
    -------
    tuple : (resolved_target, source_population, resolution_log)
    """
    print
    print("_________CONTEXTUAL INHERITANCE RECURRENCE__________")
    print()

    if genes is None:
        genes = []
    if alleles is None:
        alleles = []
    if migrations is None:
        migrations = []

    selected = None
    term_list = None
    word = None   # <-- THIS fixes the UnboundLocalError

    print(f"processing for term  --  {term}")

    try:
        weighted = {}
        if term.lower() in population_dict:
            genes.append(term)
            term_list = population_dict[term]
            weighted[term] = weighted.get(term, 0) + 2

        if term_list:
            for word in term_list:
                if word in parts:
                    alleles.append(word)
                    weighted[term] = weighted.get(term, 0) + 1
        
            
        for _, other_pop in wave_map:
            for k, v in other_pop.items():
                if term.lower() == k:
                    genes.append(k)
                    weighted[term] = weighted.get(k, 0) + 2
                if term.lower() in v:
                    alleles.append(k)
                    weighted[term] = weighted.get(k, 0) + 1

        if not weighted:
                print("..no weighted context was found..")
                return term, population_dict, resolution_log
        selected = max(weighted, key=weighted.get)

        print("context References")
        for x, y in weighted.items():
            print(f"{x} --- score: {v}")                                                                                                      
        
        drift = {
                        'genes':      genes.copy(),
                        'variations': alleles.copy()
                    }
        resolution_log['inheritance'] = drift

    except Exception as e:
        print(f"[resolver] error: {e}")

        print(f"[resolver] '{term}' not found as key at depth {depth}, returning None")
        return None, None, resolution_log
    return selected if selected else term, weighted, resolution_log




# ─────────────────────────────────────────────────────────────────
#  MAIN ENTRY POINT
#  called by Interpreter.route_command() (and later route_question etc.)
#  parallel to the outer function that sets up tide/undercurrent
# ─────────────────────────────────────────────────────────────────

def internalize(parts, files = None, cycles = 0, utterance_id=0):
    """
    Resolves a list of tokens to a department and target.

    Parameters
    ----------
    parts        : list  — tokenized utterance (from Syntax.get_parts)
    utterance_id : int   — id for logging (can be timestamp or counter)

    Returns
    -------
    dict : {
        'department' : str,
        'target'     : str,
        'confidence' : float,   # votes for winner / total votes
        'log'        : dict     # full resolution trail
    }
    """

    print(F"SOURCE -- {__name__}  method -- internalize")
    print("-----------------------------------------------")
    print("COMMMAN ROUTING")
    print()

    if files:
        for dep, sect in SEARCHABLE_FIELDS.items():
            for pop_key, field_list in sect.items():
                for name, value in files.items():
                    if name in field_list:
                        for i, (DEP, POP) in enumerate(wave_map):
                            if dep == DEP:
      
                                POP[pop_key].extend(value)


    resolution_log = {}
    resolution_log[utterance_id] = {}
    votes = {}
    term_sources = {}  # track which dept each vote came from
    normalized = parts
    term_sources['expressions'] = []
    term_sources["candidates"] = []


    unresolved = {utterance_id : {
            'department': None,
            'target':     None,
            'confidence': 0,
            'votes': {}
        }}
    


    print("........ TARGET ANCHORS........")
    print(f" Normalized terms --    {normalized}")
    print()
    print("ANCHOR KEY     DEPARTMENT     TARGET     VOTES")
    print("-------------------------------------")
    for anchor_key in normalized:
        if anchor_key in ANCHORS:
            target, department = ANCHORS[anchor_key.lower()]
            votes[target] = votes.get(target, 0) + 2
            term_sources["candidates"].append(department)
            votes[target] = votes.get(ANCHORS[anchor_key.lower()][0], 0) +2
            resolution_log[utterance_id]['anchors'] = {
            'department': department, 'target': target, 'word': anchor_key
            }
            print(f"{anchor_key}     {department}     {target}     {votes.get(target, 0)}")
    print()
    print(f"Anchor resolution:  {resolution_log}")
    
    if not resolution_log:
        print(f"unresolved for {parts}")
        print(unresolved)
        return unresolved
    

    print()
    print()
    print("SEMANTIC RELEVANCE")
    print("________________")
    print()
    print("Term     Department     Target     Votes")
    
    for word in normalized:
        for dept_name, pop_dict in wave_map:
            for key, terms in pop_dict.items():
                if word.lower() in [t.lower() for t in terms]:
                    votes[key] = votes.get(key, 0) + 1
                    term_sources['candidates'].append(key)
                    term_sources['expressions'].append(word.lower())
                    print(f"{word}     {dept_name}     {key}     {votes.get(key, 0)}")

    print(f"[Relevance Votes] votes={votes}")

    if not votes:
        print("[resolve] no votes — unresolved")
        resolution_log[utterance_id]['result'] = 'unresolved'
        return unresolved
    
    print()
    print("_____________ VOTE SELECTION _______________")
    # ── 3. Select dominant (tide) and secondary (undercurrent) ───
    sorted_votes = sorted(votes.items(), key=lambda x: x[1], reverse=True)
    tide = sorted_votes[0][0]   # highest votes — parallel to tide
    undercurrent = sorted_votes[1][0] if len(sorted_votes) > 1 else None


    total_votes = sum(votes.values())
    confidence  = votes[tide] / total_votes
    for i, (dept, anchors) in enumerate(population_map):
        if tide in anchors:
            tide = tide
            term_sources["suggested_department"] = dept
            break
        else:
            for dept_name, gene_pool in population_map:
                if tide in gene_pool:
                    term_sources['suggested_department'] = dept_name
                    break
    
    print("Target Votes")
    print()
    print("Target      Votes")
    print("------------------")
    for k, v in votes.items():
        print(f"{k}     {v}")
    print(f"current target-- {tide}")
    print(f"target suggestion -- {undercurrent}")
    print(f"current department -- {term_sources['suggested_department'] if 'suggested_dapartment' in term_sources else "no suggestion"}")


    resolution_log[utterance_id]['initial'] = {
        'dominant':   tide,
        'secondary':  undercurrent,
        'votes':      votes,
        'confidence': confidence
    }

    print(f"[target selection] -- '{tide}'  target suggestion -- '{undercurrent}'  confidence={confidence:.2f}")


    # ── 4. Traverse inheritance for dominant term ─────────────────
    source_dept = term_sources.get("department", None)
    source_pop  = next((pop for dept, pop in wave_map if dept == source_dept), None)

    print()
    print("____________CHECKING CONTEXTUAL INHERITANCE______________")


    # if source_pop:
    #     drift, family, tracker = check_routing_inheritance(
    #         term_sources['expression'], source_pop, resolution_log, parts, max_depth=cycles
    #     )
    #     resolution_log[utterance_id]['drift'] = tracker.get('inheritance', {}), 
    #     print(f"Target drift {tide} >> {drift}")

    #     if drift:
    #         tide = drift
    #         resolution_log[utterance_id]['resolved_target'] = tide


    for term in term_sources["expressions"]:
        resolution_log[utterance_id][term] = {}
        if source_pop:
            drift, weights, tracker = check_routing_inheritance(
            term, source_pop, resolution_log, parts, max_depth=cycles
        )
            
            resolution_log[utterance_id][term]['drift'] = tracker.get('inheritance', {})

            if drift:
                if 'inheritance' in drift and drift['inheritance']:
                    for candidate in drift['inheritance']['genes']:
                        votes.get(candidate, 0) +  weights.get(candidate, 0)
                # resolution_log[utterance_id]['resolved_topic'] = respons_suggestion

    # ── 5. Resolve department from final target ───────────────────
    
    sorted_votes = sorted(votes.items(), key=lambda x: x[1], reverse=True)
    tide = sorted_votes[0][0]   # highest votes — parallel to tide
    undercurrent = sorted_votes[0][1]
    resolution_log[utterance_id]['resolved_topic'] = tide
    total_votes = sum(votes.values())
    confidence  = votes[tide] / total_votes

    print(" Final Target Analysis ")
    print("Department     Target     Votes")
    print("-------------------------------")
    for x, v in votes.items():
        dep = None
        for a in anchors:
            if x == a:
                dep = a
        print(f"{dep if dep else 'None Selected'}     {x}     {votes.get(x), 0}")


    department = None
    for dept_name, gene_pool in population_map:
        if tide in gene_pool:
            department = dept_name
            break

    # fallback 2 — walk back up the gene chain to last known dept
    if not department:
        inheritance = resolution_log.get(utterance_id, {}).get('drift', {}).get('genes', [])
        for ancestor in reversed(inheritance):
            for dept_name, gene_pool in population_map:
                if ancestor in gene_pool:
                    department = dept_name
                    tide = ancestor  # use the ancestor as target, it's a real key
                    break
            if department:
                break
        
    # fallback 3 — use the original tide from votes before traversal
    if not department:
        original_tide = resolution_log.get(utterance_id, {}).get('initial', {}).get('dominant')
        if original_tide:
            department = term_sources.get(original_tide)
            if department:
                tide = original_tide

        
    # if department == "accounting":
    #     if tide == "accounts":
    #         if "account" not in parts or "accounts" not in parts:
    #             if resolution_log[utterance_id]["initial"]["secondary"]:
    #                 tide = resolution_log[utterance_id]["initial"]["secondary"]
    #             for w in parts:
    #                 if w in ["expense", "expenses", "expnes", "expanse", "expanses", "expnse", "charges"]:
    #                     tide = "expenses"
    #                 elif w in ["income", "incomes", "inome", "icome", "incom", "salary", "payday", "pay"]:
    #                     tide = "income"
    #                 else:
    #                     tide = "accounts"

    for name, vote in votes.items():
        votes[name] = vote / total_votes

    resolution_log[utterance_id]['result'] = {
        'department': department,
        'target':     tide,
        'confidence': confidence
    }

    print("Target Resolution")
    print("-----------------")
    print(f"[resolved] final → department='{department}'  target →'{tide}'  confidence→{confidence:.2f}")

    return {utterance_id:{
        'department': department,
        'target':     tide,
        "votes":      votes,
        "confidence": confidence

    }}

    
def conversational_context(utterance, sentence_parts, files = None, cycles = 0, utterance_id=0):

    if files:
        for dep, sect in SEARCHABLE_FIELDS.items():
            for pop_key, field_list in sect.items():
                for name, value in files.items():
                    if name in field_list:
                        for i, (DEP, POP) in enumerate(wave_map):
                            if dep == DEP:
                                POP[pop_key].extend(value)


    vocab = {}
    votes = {}
    term_sources = {}
    resolution_log = {}
    resolution_log[utterance_id] = {} 
    normalized = sentence_parts
    term_sources["expressions"] = []
    term_sources["perlocutions"] = []

    print(f"Source -- {__name__}  method -- conversational_context")
    print()
    print("ANALYZING SOCIAL CONTEXT")
    print("_________________________")
    print()
    print("sentence parts:")
    print(normalized)
    print()

    print("context matches")
    print("'--------------")
    print("Expression     Perluction     Topic     Score     Probs")
    for word in normalized:
        for speech_act, context in CONTEXT_MAP.items():
            for key, terms in context.items():
                if word.lower() in [t.lower() for t in terms]:
                    print(word)
                    term_sources["expressions"].append(word)
                    term_sources["perlocutions"].append(speech_act)
                    votes[key] = votes.get(key, 0) + 1
                    print(f"{word}     {speech_act}     {key}     {votes.get(key, 0)}, {votes.get(key, 0) / len(votes)}")

    print("Initial Vote Status")
    print()
    print("Topic      Votes")
    print("------------------")
    for k, v in votes.items():
        print(f"{k}     {v}")



    if not votes:
        print("[resolve] no context found")
        if utterance_id not in resolution_log:
            resolution_log[utterance_id]['result'] = 'unresolved'
        return {utterance_id : {
            'perlocutionary_act': None,
            'topic': None,
            'suggestion': None,
            'confidence': 0

        }
        }
    
        # ── 3. Select dominant (tide) and secondary (undercurrent) ───
    sorted_votes = sorted(votes.items(), key=lambda x: x[1], reverse=True)
    respons_suggestion = sorted_votes[0][0]   # highest votes — parallel to tide
    suggestion = sorted_votes[1][0] if len(sorted_votes) > 1 else None

    total_votes = sum(votes.values())
    confidence  = votes[respons_suggestion] / total_votes

    print("Current Context")
    print("-----------------------")

    for context_name, context_dict in CONTEXT_MAP.items():
        if respons_suggestion in context_dict:
            term_sources['perlocutionary_act'] = context_name
            term_sources['topic'] = respons_suggestion
            break
    
    print(f"Perlocution -- {term_sources['perlocutionary_act']}\nSuggested Topic-- {respons_suggestion}\nConficence -- {confidence:.2f}%\nRelated -- {suggestion}")
    
    for term in term_sources["expressions"]:
        source_pop = CONTEXT_MAP.get(term_sources['perlocutionary_act'])
        resolution_log[utterance_id][term] = {}
        if source_pop:
            drift, weights, tracker = check_routing_inheritance(
            term, source_pop, resolution_log, sentence_parts, max_depth=cycles
        )
            
            resolution_log[utterance_id][term]['drift'] = tracker.get('inheritance', {})

            if drift:
                if 'inheritance' in drift and drift['inheritance']:
                    for candidate in drift['inheritance']['genes']:
                        votes.get(candidate, 0) +  weights.get(candidate, 0)

    

    sorted_votes = sorted(votes.items(), key=lambda x: x[1], reverse=True)
    respons_suggestion = sorted_votes[0][0]   # highest votes — parallel to tide
    suggestion = sorted_votes[0][1] if len(sorted_votes) > 1 else None
    resolution_log[utterance_id]['resolved_topic'] = respons_suggestion
    total_votes = sum(votes.values())
    confidence  = votes[respons_suggestion] / total_votes


    print(" Final Target Analysis ")
    print("Department     Target     Votes")
    print("-------------------------------")

    for x, v in votes.items():
        dep = None
        for a in GUIDANCE:
            if x == a:
                dep = a
        print(f"{dep if dep else 'None Selected'}     {x}     {votes.get(x), 0}")


    for context_name, context_dict in CONTEXT_MAP.items():
        if respons_suggestion in context_dict:
            term_sources['perlocutionary_act'] = context_name
            term_sources['topic'] = respons_suggestion
            break

    for a, b in votes.items():

        print(f"{a} : Confidence -- {b/total_votes}\n-------------\n")

    resolution_log[utterance_id] = {
        'perlocutionary_act': term_sources['perlocutionary_act'],
        'topic':   respons_suggestion,
        'suggestion':  suggestion,
        'expression': term_sources['expressions'],
        'votes':      votes,
        'confidence': confidence,
    }

    if not confidence:
        confidence = 0
    print("______________TOPIC RESOLUTION_________")
    print(f"[resolve] expression='{respons_suggestion}'  related='{suggestion}'  confidence={confidence:.2f}")
    return {utterance_id: {
        'perlocutionary_act': term_sources['perlocutionary_act'],
        'topic':    term_sources['topic'],
        'suggestion': suggestion,
        'confidence': votes
    }}
