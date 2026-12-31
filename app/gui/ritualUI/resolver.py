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
                     'purchase', 'transfer', 'payment', 'charge',
                     'ledger', 'record', 'post', 'journal',
                     'income',      # income resolves up to transactions
                     'expenses',    # expenses resolves up to transactions
                     'payroll'],    # payroll resolves up to transactions
    'accounts':     ['account', 'accounts', 'balance', 'balances',
                     'checking', 'savings', 'cash', 'credit',
                     'asset', 'liability', 'equity'],
    'income':       ['income', 'salary', 'paycheck', 'payday',
                     'commission', 'bonus', 'revenue', 'earnings',
                     'deposit', 'wage', 'compensation', 'direct deposit',
                     'tax return', 'capital gains', 'rent income'],
    'expenses':     ['expense', 'expenses', 'bill', 'bills',
                     'subscription', 'recurring', 'fixed', 'overhead',
                     'rent', 'utilities', 'insurance', 'maintenance',
                     'grocery', 'groceries', 'dining', 'entertainment',
                     'transportation', 'medical', 'education'],
    'taxes':        ['tax', 'taxes', 'withholding', 'returns',
                     'payable', 'filing', 'deduction'],
    'payroll':      ['payroll', 'wages', 'wage', 'salary expense',
                     'employee', 'staff', 'compensation expense'],
    'bills':        ['bill', 'bills', 'due', 'overdue', 'monthly',
                     'subscription', 'recurring payment'],
}

budgeting_population = {
    'allocations':  ['allocation', 'allocations', 'budget', 'distribute',
                     'spending plan', 'funds', 'assigned', 'category budget',
                     'expenses',    # expenses can migrate to budgeting
                     'goals'],      # goals can migrate to allocations
    'goals':        ['goal', 'goals', 'saving', 'savings', 'target',
                     'milestone', 'plan', 'objective', 'fund'],
    'planning':     ['plan', 'planning', 'forecast', 'project',
                     'estimate', 'strategy', 'roadmap'],
    'adjustments':  ['adjust', 'adjustment', 'change', 'modify',
                     'revise', 'update budget', 'rebalance'],
    'funds':        ['fund', 'funds', 'pool', 'reserve', 'set aside',
                     'earmark', 'allocation'],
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
    'navigation':   ['open', 'close', 'go to', 'switch', 'navigate',
                     'launch', 'take me to', 'back', 'home'],
    'backup':       ['backup', 'back up', 'save data', 'export data',
                     'sync', 'restore'],
    'maintenance':  ['maintenance', 'repair', 'fix', 'reset',
                     'restart', 'refresh', 'rebuild'],
    'sync':         ['sync', 'synchronize', 'update', 'refresh',
                     'pull', 'push'],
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
#  CORE TRAVERSAL
#  parallel to check_emotional_inheritance
#  deterministic: selects by weight, not random choice
# ─────────────────────────────────────────────────────────────────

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

def resolve(parts, utterance_id=0):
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
    resolution_log = {}
    resolution_log[utterance_id] = {}

    # ── 1. Anchor check — locks immediately ──────────────────────
    for word in parts:
        if word.lower() in ANCHORS:
            target, department = ANCHORS[word.lower()]
            resolution_log[utterance_id]['anchor'] = {
                'word': word, 'target': target, 'department': department
            }
            print(f"[resolve] anchor '{word}' → {department}/{target}")
            return {
                'department': department,
                'target':     target,
                'confidence': 1.0,
                'log':        resolution_log
            }

    # ── 2. Vote across all populations ───────────────────────────
    # parallel to initial tide/undercurrent selection
    votes = {}
    term_sources = {}  # track which dept each vote came from

    for word in parts:
        for dept_name, pop_dict in wave_map:
            for key, terms in pop_dict.items():
                if word.lower() in [t.lower() for t in terms]:
                    votes[key] = votes.get(key, 0) + 1
                    term_sources[key] = dept_name

    print(f"[resolve] votes={votes}")

    if not votes:
        print("[resolve] no votes — unresolved")
        resolution_log[utterance_id]['result'] = 'unresolved'
        return {
            'department': None,
            'target':     None,
            'confidence': 0.0,
            'log':        resolution_log
        }

    # ── 3. Select dominant (tide) and secondary (undercurrent) ───
    sorted_votes = sorted(votes.items(), key=lambda x: x[1], reverse=True)
    tide        = sorted_votes[0][0]   # highest votes — parallel to tide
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

    if source_pop:
        drift, family, tracker = check_routing_inheritance(
            tide, source_pop, resolution_log
        )
        resolution_log[utterance_id]['drift'] = tracker.get('inheritance', {})

        if drift:
            tide = drift
            resolution_log[utterance_id]['resolved_target'] = tide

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

    resolution_log[utterance_id]['result'] = {
        'department': department,
        'target':     tide,
        'confidence': confidence
    }

    print(f"[resolve] final → department='{department}'  target='{tide}'  confidence={confidence:.2f}")

    return {
        'department': department,
        'target':     tide,
        'confidence': confidence,
        'log':        resolution_log
    }
