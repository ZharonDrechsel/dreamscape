
from .. import semantics as prep
from datetime import datetime, date
RECURRENCE_INTERVALS = ['monthly', 'weekly', 'bi-monthly', 'quarterly', 'bi-weekly', 'variable']

INCOME_TYPES = {
    "salary": ["salary", "wage", "payroll", "payday", "work", "job", "w2"],
    "freelance": ["freelance", "contract", "1099", "consulting"],
    "one_time": ["gift", "inheritance", "taxes", "bonus", "settlement"],
    "recurring_other": ["rental", "dividend", "pension"]
}

RECURRING = ['salary', 'rental', 'pension', 'wages', 'continued', 'contract']
def validate_recurrence(data:dict, package:dict):

    if 'recurrence' not in data or not data.get('recurrence'):
        if 'frequency' in data and data['frequency']:
            data['recurrence'] = data['frequency']
        else:
            context = package.get('dependencies', {})
            for x, y in context.items():
                if str(x) in RECURRENCE_INTERVALS:
                    data['recurrence'] = str(x)
        if 'recurrence' not in data or not data.get('recurrence'):
            context = package.get('context')
            for z in context:
                if z in RECURRENCE_INTERVALS:
                    data['recurrence'] = z


    recurrence = data.get("recurrence", None)
    if recurrence and recurrence == "weekly":
        data["recurrence_interval"] = 4
    if recurrence and (recurrence == "bimonthly" or recurrence == "biweekly"):
        data["recurrence_interval"] = 2
    if recurrence and recurrence == "monthly":
        data["recurrence_interval"] = 1
    else:
        data["recurccence_interval"] = 0
    
    return data, package



def validate_salary(data: dict, package: dict, cash_flow = None):

    if data.get("float_value"):
        check_amount, passed = check_gross, passed = prep.float_context(package["float_value"][0]) 
    else:
        check_amount, passed = None, None

    if cash_flow and cash_flow == 'bills':
        if check_amount:
            data['float_value'] = check_amount
            data['payment'] = check_amount
            package['float_value'] = [check_amount]
            package['payment'] = [check_amount]

        else:
            for term in data.get("dependencies", {}).keys():
                amount, passed = prep.float_context(str(term))
                if amount:
                    data['float_value'] = amount
                    data['payment'] = amount
                    package['float_value'] = [check_amount]
                    package['payment'] = [check_amount]
                    break
                break
        return data, package

    if cash_flow and cash_flow == 'income':
        if check_amount and len(package["float_value"]) > 1:
            check_gross, passed = prep.float_context(package["float_value"][0])
            check_net, passed = prep.float_context(package["float_value"][1])

            if check_gross and check_net:
                data["gross_amount"] = check_gross if check_gross > check_net else check_net
                data["net_amount"] = check_net if check_gross > check_net else check_gross

            elif check_gross or check_net:
                for term in package.get("dependencies", {}).keys():
                    amount, passed = prep.float_context(str(term))
                    if amount:
                        if check_gross is None:
                            check_gross = amount
                        else:
                            check_net = amount
                if check_gross:
                    data["gross_amount"] = check_gross
                if check_net:
                    data["net_amount"] = check_net

            else:
                gross = data.get("gross", '')
                net = data.get("net", '')
        return data, package


        # check_gross, passed = prep.float_context(gross)
        # check_net, check = prep.float_context(net)

        # if check_gross:
        #     data["gross_amount"] = check_gross
        # if check_net:
        #     data["net_amount"] = check_net

        


def get_occurences(data:dict, package:dict, cash_flow = None):
    print("Checking for date and it should not be missing this ")
    date_entry = data.get("date", "pass")
    if not date_entry:
        print("no date entry found..........")
    if isinstance(data['date'], date):
        return data, package
    try:
        print("Trying date check")   
        date_entry = datetime.strptime(data["date"], "%m/%d/%Y" ).date()
        data['date'] = date_entry
        package['date'] = [date_entry]
        print(f"found date {data['date'] if 'date' in data else 'not found'} ")
    except Exception:
        date_entry = None
        print("not a valid date")
    
    if cash_flow and cash_flow == 'income':
        data["first_occurrence"] = date_entry
        data["next_occurrence"] = date_entry
        data["creation_date"] = date_entry
        return data, package
    elif cash_flow and cash_flow == 'bills':
        print("This cash flw is a bill")
        data['due_date'] = date_entry
        data['initial_due_date'] = date_entry
        print("Detes set ------")
        return data, package
    return data, package


def validate_income(data:dict, package:dict):

    income_type = data.get("account_name", None)
    

    if income_type:
        for k, v in INCOME_TYPES.items():
            if income_type in v:
                data["classification"] = k

    else:
        dependencies = package["dependencies"]
        for key in dependencies.keys():
            for x, y in INCOME_TYPES.items():
                if key in y:
                    data["classification"] = str(x)
                elif str(x) == "income":
                    data["classification"] = "salary"
                    data["is_recurring"] = True
    if 'classification' not in package or not package['classification']:
        for w in package['context']:
            for x, y in INCOME_TYPES.items():
                if w in y:
                    data["classification"] = x
                elif x in ["income", "incomes"]:
                    data["classification"] = "salary"
                    data["is_recurring"] = True
   
    if 'classification' in data and data['classification']:
        if 'is_recurring' in data and not 'is_recurring':
            if 'classification' in data and data['classification']:
                if data['classification'] in INCOME_TYPES['salary'] or data['classification'] in INCOME_TYPES['recurring_other']:
                    data['is_recurring'] = True
                elif data['classification'] in INCOME_TYPES['one_time']:
                    data['is_recurring'] = False
                elif data['classification'] in INCOME_TYPES['freelance']:
                    if data['classification'] in ['contract', 'consulting']:
                        data['is_recurring'] = True
                    else:
                        data['is_recurring'] = False
    return data, package

def validate_source(data, package):

    # canditates = []
    # for key, dep in package["dependencies"].items():
    #     if key in data or key in data.values():
    #         pass
    #     else:
    #         if dep not in ["prep", "conj", "det", 'npadvmod', 'acomp', 'ROOT']:
    #             canditates.append(str(key))
    # if canditates:
    #     data["source"] = ' '.join(canditates)
    # return data, package

    VALID_DEPS = {'nsubj', 'compound', 'pobj'}  # only what you actually want

    candidates = []
    for key, dep in package["dependencies"].items():
        if str(key) in data or str(key) in data.values():
            continue
        if dep in VALID_DEPS:
            candidates.append(str(key))
    
    if candidates:
        data["source"] = ' '.join(candidates)
    return data, package

def extract_name(data, unlocked, cashflow = None):
    UNCOMMON_NAMES = ['subscription', 'subscriptions', 'loan', 'loans', 
                      'mortgage', 'membership', 'condo', 'clubs', 'upkeep', 
                      'streaming', 'software']
    
    uncommon_types = []
    nouns = []
    for k in unlocked['context']:
        if k in UNCOMMON_NAMES:
            uncommon_types.append(k)
            break
    expressions = unlocked['expressions']
    for index, item in enumerate(expressions):
        if item[0].lower() == 'for':
            if index > 0 and index + 1 < len(expressions):
                prev_word = str(expressions[index - 1][0]).lower()
                if prev_word in ('income', 'salary'):
                    # Collect consecutive NNP tokens after 'for'
                    i = index + 1
                    while i < len(expressions) and expressions[i][1] == 'NNP':
                        nouns.append(str(expressions[i][0]))
                        i += 1
    
    string_name = ' '.join(nouns + uncommon_types)
    data['name'] = string_name
    return data, unlocked


# def extract_name(data, unlocked, cashflow = None):
#     UNCOMMON_NAMES = ['subscription', 'subscriptions', 'loan', 'loans', 
#                       'mortgage', 'membership', 'condo', 'clubs', 'upkeep', 
#                       'streaming', 'software']
    
#     # Domain words we absolutely want to exclude from the final entity name
#     DOMAIN_EXCLUSIONS = ['income', 'salary', 'transaction', 'bucks', 'dollars', 'please']
    
#     uncommon_types = []
#     nouns = []
    
#     for k in unlocked['context']:
#         if k in UNCOMMON_NAMES:
#             uncommon_types.append(k)
#             break
            
#     expressions = unlocked['expressions']
#     for index, item in enumerate(expressions):
#         if item[0].lower() == 'for':
#             if index > 0 and index + 1 < len(expressions):
#                 prev_word = str(expressions[index - 1][0]).lower()
#                 if prev_word in ('income', 'salary'):
#                     i = index + 1
#                     while i < len(expressions):
#                         word = str(expressions[i][0])
#                         tag = expressions[i][1]
                        
#                         # 1. Stop instantly if we hit a numeric value or a standard number tag
#                         if tag == 'CD' or word.replace('.', '', 1).isdigit():
#                             break
                            
#                         # 2. Only collect it if it's a Proper Noun AND not a stray domain word
#                         if tag == 'NNP' and word.lower() not in DOMAIN_EXCLUSIONS:
#                             nouns.append(word)
                        
#                         i += 1
    
#     # 3. Only use uncommon_types if we failed to find a specific proper noun string
#     if nouns:
#         string_name = ' '.join(nouns)
#     else:
#         string_name = ' '.join(uncommon_types)
        
#     data['name'] = string_name.strip()
#     return data, unlocked