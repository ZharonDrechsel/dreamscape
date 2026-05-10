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

# ['transactions', 'entered', 'transaction', 'history', 'descriptions' , 'journal', 
#  'entries', 'purchase', 'entry', 'primary', 'seperate', 'secondary', 'double entry', 
#  'match', 'transfer', 'check', 'depost', 'purchased', 'bought', 'paid', 'withdrawal', 'withdrew', 
#  'deposited']

# []

# ['allocation', 'category', 'budget', 'expeditures', 'budgeting', 
#  'strategies', 'expenditure',  'spending', 'habits', 'availible funds', 'allocated', 
#  'expenditures', 'plans', 'future', 'goal', 'planning', 'plan']

# ['access', 'system', 'profile', 'department', 'logging', 'operating', 'operations', 'files', 'corrupted', 'loading']
# ['navigate', 'around', 'pages', 'access', 'find', 'navigation', 'tabs',  'page', 'get back', 'where I started']

# ['account', 'balances',  'balance', 'accounts', 'receivable', 'asset', 'liablity',  'liabilties', 'code', 'common stock', 'retained earnings']
SEARCHABLE_FIELDS = {
    "accounting": { "accounts": ["account_name", "account_code", "account_number", "account_type"], 
                    "transactions": ["transaction_type", "transaction_number", "transaction_classifier", "description"],
                    "income": ["source", "recurrence"],
                    "expenses": ["name", "recurrence", "routing", "status"]},
    "budgeting" : {
                    "allocations": ["name", "frequency", "necessity"],
    }
}
# ─────────────────────────────────────────────────────────────────
#  GENE POOLS  —  top level targets per department
#  parallel to happy_gene_pool, sad_gene_pool etc.
# ─────────────────────────────────────────────────────────────────

accounting_gene_pool = ['transactions', 'accounts', 'income', 
                        'expenses', 'taxes', 'payroll', 'bills']

budgeting_gene_pool  = ['allocations', 'goals', 'planning', 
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

accounting_population = {
    'transactions': ['transaction', 'transactions', 'entry', 'entries',
                      'transfer', 'charge','ledger', 'record', 'post', 'journal',
                      'entered', 'history', 'primary', 'seperate', 'secondary', 'double entry',
                      'match', 'purchased', 'bought', 'paid', 'withdrew', 'withdraw', 'desposited', 'despositing'],   
    'accounts':     ['account', 'accounts', 'balance', 'balances', 'account balance',
                    'credit', 'account code', 'account type', 'receivable', 'receivables'
                     'asset', 'liability', 'equity', 'income account', 'expense account',
                     'income accounts', 'expense accounts', 'code', 'retained'],
    'income':       ['income', 'salary', 'paycheck', 'payday',
                     'commission', 'bonus', 'revenue', 'earnings', 'status',
                     'wage', 'compensation', 'direct deposit', 'balance', 'wages', 'money',
                      'paycheck', 'sourece', 'tax returns', 'capital gains', 'rent income'],
    'expenses':     ['expense', 'expenses', 'bill', 'bills', 'spending', 'owed', 
                     'subscription', 'fixed', 'overhead', 'variable',  'owe', 'outstanding', 
                     'rent', 'utilities', 'insurance', 'maintenance', 'status', 'overcharge', 
                      'due', 'payment', 'charge', 'paid', 'purchase', 'due date'],
    'taxes':        ['tax', 'taxes', 'withholding', 'returns',
                     'payable', 'filing', 'deduction', 'payment', 'owed'],
    'payroll':      ['payroll', 'wages', 'wage', 'salary expense',
                     'employee', 'staff', 'compensation expense'],
    'bills':        ['bill', 'bills', 'due', 'overdue', 'monthly',
                     'subscription', 'recurring payment'],
}

budgeting_population = {
    'allocations':  ['allocation', 'allocations', 'budget', 'distribute',
                     'spending plan', 'funds', 'assigned', 'category budget',
                     'expenses', 'expenditure', 'expenditures', 'habits', 'category'],      
    'goals':        ['goal', 'goals', 'saving', 'savings', 'target',
                     'milestone', 'plan', 'objective', 'fund', 'future'],
    'planning':     ['plan', 'planning', 'forecast', 'project',
                     'estimate', 'strategy', 'roadmap', 'strategies', 'future' ''],

    'funds':        ['fund', 'funds', 'pool', 'reserve', 'set aside', 'spending', 'habits'
                     'earmark', 'allocation', 'availible', 'availibile funds'],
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
    'transaction':  ('transactions', 'accounting'),
    'transactions': ('transactions', 'accounting'),
    'invoice':      ('invoices',     'business'),
    'payroll':      ('payroll',      'accounting'),
    'allocation':   ('allocations',  'budgeting'),
    'allocations':  ('allocations',  'budgeting'),
    'budget':       ('allocations',  'budgeting'),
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

GUIDANCE = { 
    "orientation" : {"intro":   
                        [ 'start', 'begin', 'lost', 'first', 'confused', 'guide', 'guidance',
                            'orientation',  'getting started', 'where to start', 'not sure',
                            'do first', 'what first', 'what to to', 'get started', 'where to start'],

                    "navigation" :
                        ['navigate', 'naviagtion', 'pages', 'where', 'around', 'pages', 'access',
                            'lost', 'directions', 'move', 'page', 'room', 'find', 'tabs',
                            'change sections','get to', 'navigate to', 'switch pages', 'find my way']},

    'support' :    {"system" :        
                        ['support', 'help', 'stuck', 'assist', 'problems', 'problem', 'assist',
                            'assistance', 'lost', 'fix', 'fixed', 'configure',
                            'system', 'provide', 'provide support', "isn't working", 'not working']}
}



INFORMATON = { "data" : {"general" :
                                   ['was', 'that', 'on', 'to', 'from', 'me', 
                                    'for', 'is', 'if', 'a', 'in', 'is', 'there', 'does', 'any', 'an', 'some', 'be', 'it'] } }


# ['navigate', 'around', 'pages', 'access', 'find', 'navigation', 'tabs',  'page', 'get back', 'where I started']

# ACKNOWLEDGE = {
# #     "information" :     ['is', 'was', 'am', 'are', 'know', 'is being', 'was being']
# # }
# ANSWER = { "confirm" : ['comfirm', 'confirmation', 'validate', 'verify', 'afirm', 'establish'],
#         "respond" : ['respond']}


CONTEXT_MAP = {"guidance": GUIDANCE}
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

class SocialInheritance:
    def __init__(self, role: str, text: str):
        pass


def check_routing_inheritance(term, population_dict, resolution_log,
                               depth=0, max_depth=5,
                               genes=None, alleles=None,
                               migrations=None, migration_event=False):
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

    if genes is None:
        genes = []
    if alleles is None:
        alleles = []
    if migrations is None:
        migrations = []

    print(f"\n[resolver] depth={depth}  term='{term}'")

    try:
        for key in population_dict:
            if key.lower() == term.lower():
                print(f"[resolver] '{term}' matched key '{key}' at depth {depth}")

                term_list = population_dict[key]

                if term_list:
                    # ── Weight selection (vs random.choice in emotion model) ──
                    # Count how many terms in this list also appear as keys
                    # (i.e. have their own identity) — prefer those
                    # Exclude self-references to prevent infinite loops
                    weighted = {}
                    for candidate in term_list:
                        if candidate.lower() == key.lower():
                            continue  # skip self-reference
                        score = 0
                        # candidate is a key in current population → strong signal
                        if candidate in population_dict:
                            score += 2
                        # candidate is a key in any other population → migration signal  
                        for _, other_pop in wave_map:
                            if candidate in other_pop:
                                score += 1
                        weighted[candidate] = score

                    if not weighted:
                        # all candidates were self-references — already resolved
                        return key, population_dict, resolution_log

                    # select highest scoring candidate
                    selected = max(weighted, key=weighted.get)
                    print(f"[resolver] weighted selection: {weighted}")
                    print(f"[resolver] selected='{selected}'")

                    genes.append(key)
                    alleles.append(selected)

                    drift = {
                        'genes':      genes.copy(),
                        'variations': alleles.copy()
                    }
                    resolution_log['inheritance'] = drift

                    if depth + 1 >= max_depth:
                        print(f"[resolver] max depth {max_depth} reached, returning '{selected}'")
                        return selected, population_dict, resolution_log

                # ── Migration event (cross-department) ───────────────────
                if migration_event:
                    print("[resolver] migration event active — searching all departments")
                    matched_dept = None
                    for dept_name, dept_dict in wave_map:
                        if population_dict is dept_dict:
                            matched_dept = dept_name

                    for dept_name, dept_dict in wave_map:
                        migration_pair = (term, dept_name)
                        if migration_pair not in [(m['term'], m['department']) 
                                                   for m in migrations]:
                            migrations.append({
                                'selection':   selected if term_list else term,
                                'term':        term,
                                'department':  dept_name
                            })

                        if migrations:
                            resolution_log['migration'] = migrations

                        inherited, source, final_log = check_routing_inheritance(
                            selected if term_list else term,
                            dept_dict, resolution_log,
                            depth=depth + 1,
                            genes=genes, alleles=alleles,
                            migrations=migrations,
                            migration_event=True
                        )

                        if inherited is None:
                            return (selected if term_list else term), population_dict, resolution_log

                        final_log['cross_department'] = (inherited, dept_name)
                        return inherited, population_dict, final_log

                else:
                    # ── Standard recursion within same population ─────────
                    inherited, source, final_log = check_routing_inheritance(
                        selected if term_list else term,
                        population_dict, resolution_log,
                        depth=depth + 1,
                        genes=genes, alleles=alleles
                    )

                    if inherited is None:
                        print(f"[resolver] no deeper resolution, returning '{selected}'")
                        return (selected if term_list else term), population_dict, resolution_log

                    return inherited, source, final_log

    except RecursionError:
        print("[resolver] recursion limit hit")
    except Exception as e:
        print(f"[resolver] error: {e}")

    print(f"[resolver] '{term}' not found as key at depth {depth}, returning None")
    return None, None, resolution_log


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
    print()
    print("Extending vocabulary")
    
    if files:
        for dep, sect in SEARCHABLE_FIELDS.items():
            for pop_key, field_list in sect.items():
                for name, value in files.items():
                    if name in field_list:
                        print(f"found match in vocab.....{name}")
                        for i, (DEP, POP) in enumerate(wave_map):
                            if dep == DEP:
                                print(f"extending the {dep} vocabulary")
                                POP[pop_key].extend(value)

    # for dep, sect in SEARCHABLE_FIELDS.items():
    #     fields = sect.get()


 
    resolution_log = {}
    resolution_log[utterance_id] = {}
    unresolved = {utterance_id : {
            'department': None,
            'target':     None
        }}
    

    normalized = []
    for word in parts:
        term = word.strip('?.,!')
        for key, variations in ANCHOR_KEYS.items():
            if word.lower() in variations:
                term = key
            normalized.append(term)

    print("checking anchors........")
    print(normalized)
    for anchor_key in normalized:
        if anchor_key in ANCHORS:
            print(f"Found anchor key -- {anchor_key}")
            target, department = ANCHORS[anchor_key.lower()]
            resolution_log[utterance_id]['anchor'] = {
            'department': department, 'target': target, 'word': anchor_key
            }
    
    if not resolution_log:
        return unresolved

    votes = {}
    term_sources = {}  # track which dept each vote came from

    for word in normalized:
        for dept_name, pop_dict in wave_map:
            for key, terms in pop_dict.items():
                if word.lower() in [t.lower() for t in terms]:
                    votes[key] = votes.get(key, 0) + 1
                    term_sources[dept_name] = key
                    term_sources['expression'] = word.lower() 

    print(f"[resolve] votes={votes}")

    if not votes:
        print("[resolve] no votes — unresolved")
        resolution_log[utterance_id]['result'] = 'unresolved'
        return unresolved
        # return {
        #     'department': None,
        #     'target':     None,
        #     'confidence': 0.0,
        #     'log':        resolution_log
        # }

    # ── 3. Select dominant (tide) and secondary (undercurrent) ───
    sorted_votes = sorted(votes.items(), key=lambda x: x[1], reverse=True)
    tide = sorted_votes[0][0]   # highest votes — parallel to tide
    undercurrent = sorted_votes[1][0] if len(sorted_votes) > 1 else None

    total_votes = sum(votes.values())
    confidence  = votes[tide] / total_votes

    resolution_log[utterance_id]['initial'] = {
        'dominant':   tide,
        'secondary':  undercurrent,
        'votes':      votes,
        'confidence': confidence
    }

    print(f"[resolve] tide='{tide}'  undercurrent='{undercurrent}'  confidence={confidence:.2f}")


    # ── 4. Traverse inheritance for dominant term ─────────────────
    source_dept = term_sources.get(tide)
    source_pop  = next((pop for dept, pop in wave_map if dept == source_dept), None)

    print()
    print("CHECKING INHERITANCE")
    print("--------------------")

    if source_pop:
        drift, family, tracker = check_routing_inheritance(
            tide, source_pop, resolution_log, max_depth=cycles
        )
        resolution_log[utterance_id]['drift'] = tracker.get('inheritance', {}), 
        print(f"Target drift {tide} >> {drift}")

        if drift:
            tide = drift
            resolution_log[utterance_id]['resolved_target'] = tide
            
    print("updated resolution log")
    print("----------------------")
    print(resolution_log)
    # ── 5. Resolve department from final target ───────────────────
    department = None
    for dept_name, gene_pool in population_map:
        if tide in gene_pool:
            department = dept_name
            break

    # fallback 1 — check term_sources for the resolved tide
    if not department:
        department = term_sources.get(tide)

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


        
    if department == "accounting":
        if tide == "accounts":
            if "account" not in parts or "accounts" not in parts:
                if resolution_log[utterance_id]["initial"]["secondary"]:
                    tide = resolution_log[utterance_id]["initial"]["secondary"]
                else:
                    if any(parts in ["expense", "expenses", "expnes", "expanse", "expanses", "expnse", "charges"]):
                        tide = "expenses"
                    elif any(parts) in ["income", "incomes", "inome", "icome", "incom", "salary", "payday", "pay"]:
                        tide = "income"



    resolution_log[utterance_id]['result'] = {
        'department': department,
        'target':     tide,
        'confidence': confidence
    }

    print(f"[resolve] final → department='{department}'  target='{tide}'  confidence={confidence:.2f}")

    return {utterance_id:{
        'department': department,
        'target':     tide,

    }}

    
def conversational_context(sentence_parts, files = None, cycles = 0, utterance_id=0):

    if files:
        for dep, sect in SEARCHABLE_FIELDS.items():
            for pop_key, field_list in sect.items():
                for name, value in files.items():
                    if name in field_list:
                        for i, (DEP, POP) in enumerate(wave_map):
                            if dep == DEP:
                                POP[pop_key].extend(value)


    vocab = []
    votes = {}
    term_sources = {}
    resolution_log = {}
    resolution_log[utterance_id] = {} 
    normalized = []
    parts = sentence_parts

    print(f"Source -- {__name__}  method -- conversational_context")
    print("clening parts for standardization.......")

    for word in parts:
        term = word
        for key, variations in ANCHOR_KEYS.items():
            if word.lower() in variations:
                term = key
                vocab.append(term)
        normalized.append(term)
    print(normalized)
    print(f"Normalized tokens:  {normalized}")
    # for word in normalized:
    #     for speech_act, context in CONTEXT_MAP:
    #         for key, terms in context.items():
    #             if word.lower() in [t.lower() for t in terms]:
    #                 print(word)
    #                 votes[key] = votes.get(key, 0) + 1
    #                 term_sources['social_act']=speech_act
    #                 term_sources[speech_act] = key
    #                 term_sources['expression'] = word.lower() 

    # print(f"[resolve] votes={votes}")
    # print("terms and sources:", term_sources)

    print()
    print("Checking anchors for recogition........")
    # for speech_act, context in CONTEXT_MAP.items():
    #     for key, terms in context.items():
    #         for a, b in terms:
    #             if word.lower() in b:


    for token in normalized:
        for context_name, context_dict in CONTEXT_MAP.items():
            for subcontext_name, subcontext_dict in context_dict.items():
                for list_name, word_list in subcontext_dict.items():
                    if token in word_list:
                        votes[context_name] = votes.get(context_name, 0) + 1
                        term_sources['intent']=context_name
                        term_sources['topic'] = subcontext_name
                        term_sources['suggestion'] = list_name
                        term_sources['expression'] = word.lower() 

    print(f"[resolve] votes={votes}")
    print("terms and sources:", term_sources)

    if not votes:
        print("[resolve] no votes — unresolved")
        if utterance_id not in resolution_log:
            resolution_log[utterance_id]['result'] = 'unresolved'
        return {utterance_id : {
            'intent': None,
            'topic': None,
            'suggestion': None

        }
        }
    print("starting recurrence for context......")
        # ── 3. Select dominant (tide) and secondary (undercurrent) ───
    sorted_votes = sorted(votes.items(), key=lambda x: x[1], reverse=True)
    respons_suggestion = sorted_votes[0][0]   # highest votes — parallel to tide
    meaning = sorted_votes[1][0] if len(sorted_votes) > 1 else None

    total_votes = sum(votes.values())
    confidence  = votes[respons_suggestion] / total_votes


    # response = suggest_response(objective, social_role)
    source_pop = CONTEXT_MAP.get(respons_suggestion)

    if source_pop:
        drift, family, tracker = check_routing_inheritance(
            respons_suggestion, source_pop, resolution_log, max_depth=cycles
        )
        resolution_log[utterance_id]['drift'] = tracker.get('inheritance', {})

        if drift:
            respons_suggestion = drift
            resolution_log[utterance_id]['resolved_topic'] = respons_suggestion



    resolution_log[utterance_id] = {
        'intent': term_sources['intent'],
        'topic':   respons_suggestion,
        'suggestion':  term_sources['suggestion'],
        'expression': term_sources['expression'],
        'votes':      votes,
        'confidence': confidence,
    }

    
    print(f"[resolve] expression='{respons_suggestion}'  related='{meaning}'  confidence={confidence:.2f}")
    return {utterance_id: {
        'intent': term_sources['intent'],
        'topic':    term_sources['topic'],
        'suggestion': term_sources['suggestion']
    }}

# def prep_logs(objective:str, structure:str = None, parts = None, tags:list = None, files:dict = None, utterance_id = 0):
#     SEARCHABLE_FIELDS = None

#     if files:
#         for dep, sect in SEARCHABLE_FIELDS.items():
#             for pop_key, field_list in sect.items():
#                 for name, value in files.items():
#                     if name in field_list:
#                         for i, (DEP, POP) in enumerate(wave_map):
#                             if dep == DEP:
#                                 POP[pop_key].extend(value)


#     vocab = []
#     votes = {}
#     term_sources = {}
#     resolution_log = {}
#     resolution_log[utterance_id] = {} 
#     normalized = []
#     parts = parts

#     print(f"Source -- {__name__}  method -- conversational_context")
#     print("clening parts for standardization.......")

#     for word in parts:
#         term = word
#         for key, variations in ANCHOR_KEYS.items():
#             if word.lower() in variations:
#                 term = key
#                 vocab.append(term)
#         normalized.append(term)
#     print(normalized)
#     print(f"Normalized tokens:  {normalized}")
#     references = internalize()

# def suggest_response(transformation, intent):

    # match (transformation, intent):
    #     case ('statement', 'complain') | ('question', 'inquire'):
    #         return 'guidance'
    #     case ('question', 'complain') | ('statement', 'inform') | ('statement', 'confirm'):
    #         return 'acknowledge'
    #     case ('statement', 'request') | ('question', 'request') | ('statement', 'invite') | ('command', 'inform'):
    #         return 'accept'
    #     case ('question', 'confirm') | ('command', 'confirm'):
    #         return 'confirm'
    #     case ('statement', 'greet') | ('question', 'greet'):
    #         return 'greet'
    #     case ('question', 'ask'):
    #         return 'answer'
    #     case ('command', 'inform'):
    #         pass



        



# def evaluate_semantics(self, parts, data : dict):

#     pass
#     matches = [x for x in data.values()]
#     stop_words = {"a", "an", "the", "for", "to", "of", "and", "or", "new", "my"}
#     assigned = []
#     cleaned = []
#     for word in parts:
#         if word not in stop_words:
#             cleaned.append(word)

#         for category in matches:
#             if word in category and word not in assigned:
#                 assigned.append(word)

#         if word not in assigned:
#             cleaned.append(word)
#     "add a new groceries allocation for 100 weekly"
#     "add an alloation for grocieres weekly for 100"
#     "create a new allocation grocieres weekly 100 need"
#     "make a weekly groceries allocation for 100"
#     "add a 100 weekly grocery allocation /allcoation for groceries."
    

    ## what do these all have in common?

    # !. They all start with a strong command verb
    # 3. grocereis and allocation are interchangable
    # 4 almost every time the amount is ner the end
    # realisticaly amount can appear anywhere
    # natrually it will be near the end.  
    #
# stop_words = ["a", "for" ]
# terms = ["add", "new", "groceries", "allocation", "100", "weekly"]
 # detected_words = ["add", "new", "allocations", 100, "weekly"]z



#  'i tried this but i kept crashing my spreadsheet and had to restart all over', 