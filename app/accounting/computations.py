
from datetime import datetime, date
from itertools import count





    #self.file_manager = file_manager
    # self.projected_income =  None #0.0 #self.total_projected_income()
    # self.differential = None # 0.0 # self.income_differential()
    # self.funds = None #0.0 #self.projected_funds()
    # self.income = None #0.0#self.current_income()
    # self.total_bills = None #0.0 #self.fixed_expenses()


def initialize_computations():
    pass
    # print(self)
    # self.projected_income = self.total_projected_income()
    # self.differential = self.income_differential()
    # self.funds = self.projected_funds()
    # self.income = self.current_income()
    # self.total_bills = self.fixed_expenses()
    


    
    

# def expense_rate(self, value):
#     income = self.current_income()
#     rate = float(value) / float(income)
#     return rate




# def maximum_savings(self):
#     expenses = self.file_manager.calculate_monthly_expenses()
#     expense_rate = self.file_manager.calculate_expense_rate()
#     income = self.file_manager.calculate_current_income()

#     savings_rate  = (income - expenses - income * (expense_rate) **2) / income * (1 - expense_rate)
#     savings = savings_rate * income
#     self.file_manager.expected_savings_var.set(savings)



# def due_date(self, day):
#         today = datetime.now()
#         next_due_date = datetime(today.year, today.month, int(day))
#         if next_due_date < today:
#             next_due_date = datetime(today.year, today.month + 1, int(day))
#         return next_due_date
    

# def income_differential(self):

#     projected_amounts = []
#     actual_amounts = []
#     print(self)
#     for income in self.file_manager.monthly_incomes_widget:
#         income['amount'] = float(income['amount'])
#         projected_amounts.append(income['amount'])
        
    
#     for amount in self.file_manager.actual_income_widget:
#         amount = float(amount)
#         actual_amounts.append(amount)
        
#     income_differentials = []
#     for projected, actual in zip(projected_amounts, actual_amounts):
#         difference = round((actual - projected), 2)
#         income_differentials.append(difference)
    
#     return income_differentials


# def current_income(self):
#         total = 0
#         try:
#             if self.file_manager.actual_income_widget:
#                 for income in self.file_manager.actual_income_widget:
#                     total+=float(income)
#             else:
#                 total = 0
#         except Exception as e:
#             print("error", e)
#         print(total)

#         return total
    
def total_income(incomes):
    amounts = []
    for income in incomes:
        amounts.append(income.amount)
    total = sum(amounts)
    return total


# def current_expenses(self):
#     total = 0
#     if self.file_manager.monthly_expense_widget:
#         all_values = []
#         for keys, values in self.file_manager.monthly_expense_widget.items():
#             for  key, value in values.items():
#                 if key == 'amount':
#                     value = float(value)
#                     all_values.append(value)
#                     total = sum(all_values)
#     else:
#         total = 0

#     return total

# #  calculates the amount lefte over after subtracting fixed bills from total income
# def projected_funds(self):
#     projected_income = Computations.total_projected_income(self)
#     bills = Computations.current_expenses(self)
#     projected_funds = projected_income - bills
#     return projected_funds


# def total_projected_income(self):
#     total = 0

#     if self.file_manager.monthly_incomes_widget:
#         for income in self.file_manager.monthly_incomes_widget:
#             total += float(income['amount'])
#     return total

# # calculates the available funds for allocations by subtracting the monthly savings goal.
# def monthly_budget(self):
#     funds = Computations.projected_funds(self)
#     budget = float(funds) 
#     return budget


def test_calc(self, value):
    new = value + 5

    
#____


def total_expenses(self, current, variable):
    return sum(current) + sum(variable)


def allocated_expenses(nums:list, base:int ):
    # if fixed and not variable:
    #     if isinstance(fixed, list ):
    #         amounts = []
    #         total_var = 0
    #         allocated_amount = 0
    #         for bill, recurrence in fixed.items():
    #             periods = recurrence
    #             if not isinstance(bill, (int, float)):
    #                 try:
    #                     bill = float(bill)
    #                 except (ValueError, TypeError):
    #                     bill = 0.00
    #             if not isinstance(recurrence, int):
    #                 try:
    #                     periods = int(recurrence)
    #                 except (ValueError, TypeError):
    #                     periods = 1
    #             amount = bill / recurrence 
    #             amounts.append(amount)
                
    #         total_var = sum(amounts)
    #         return total_var
        
    # else:
    #     if variable and not fixed:

    #         if isinstance(variable, list):
    #             spending = []
    #             for var in variable:
    #                 amount = var.get('amount', 0)
    #                 if periods:
    #                     split = periods
    #                     allocated_amount = float(amount) / split
    #                     spending.append(allocated_amount)
    #             allocated_amount = sum(spending)
    #             return allocated_amount
    
    #         else:
    #             return 0.00
    #     else:
    #         return 0.00
    #     def allocated_expenses(expenses: dict):
    total = 0.00

    if base == 0:
        return 0.00
    for amount in nums:
        try:
            amt = float(amount)
        except:
            amt = 0.00
 
        total += amt / base

    return total


def total_projected_income(projection = None, occurences = None):
    if not projection:
        return 0.00
    if isinstance(projection, float) and isinstance(occurences, None):
        return projection * occurences
    else:
        if not isinstance(projection, list) and  not isinstance(occurences, list):
            return 0.00
        elif isinstance(projection, list) and isinstance(occurences, list):
            if len(projection) != len(occurences):
                return 0.00  
            total = 0
            for income, occurence in zip(projection, occurences):
                amount = income * occurence
                total += amount
            return total
        else:
            return 0.00
        
      

def get_income_amount(data:list):
    if not isinstance(data, list):
        return 0.00
    if not data:
        return 0.00
    my_income = 0
    for amount in data:
        try:
           total += amount
        except TypeError:
            try:
                amount = float(amount)
            except (ValueError, TypeError):
                amount = 0.00
        my_income += amount
    if my_income:
        return my_income
    else:
        return 0.00
    

def total_fixed_expenses(expenses:list):
    if not isinstance(expenses, list):
        return 0.00
    if not expenses:
        return 0.00
    total = 0
    for amount in expenses:
        try:
            total += amount
        except TypeError:
            if not isinstance(amount, (int, float)):
                try:
                    amount = float(amount)
                except (ValueError, TypeError):
                    amount = 0.00   
            total += amount
        
    if total:
        return total
    else:
        return 0.00
    

    
def total_variable_expenses(expenses):
    if not isinstance(expenses, list):
        return 0.00
    if not expenses:
        return 0.00
    total = 0
    for expense in expenses:
        amount = expense.get('amount', 0)
        try:
            total += amount
        except TypeError:
            try:
                amount = float(amount)
            except (ValueError, TypeError):
                amount = 0.00
        total += amount

    if total:
        return total
    else:
        return 0.00
    
def total_obligations(fixed:float, variable:float):

    if not fixed and not variable:
        return 0.00
    try:
        total_obligations = fixed + variable
    except TypeError:
        fixed = 0.00

    if total_obligations:
        return total_obligations
    else:
        return 0.00
    
def available_funds(income:float, obligations:float):
    funds = income - obligations
    if funds:
        return funds
    else:
        return 0.00


def percentage_anchor(income: float, amount:float):
    x = 0.00
    x = round(amount / income, 2)
    return x


def percent_allocations(income:float, percent:float, amount:float, expenses:float, classification = "spending"):
    x = 0.00
    x = percentage_anchor(income, amount)

    
    i = income
    s = amount
    p = percent
    e = expenses

    if classification == "spending":
        contribution = (i - e - (i * (1-x) ** 2)) / (i*x)


    
    if classification == "spending":
        spending = income* contribution
        savingss = income - spending - expenses
        return {"spending": spending, "savings": savingss, "expenses": expenses}
    elif classification == "savings":
        savings = income * contribution
        spending = income - savings - expenses
        return {"spending": spending, "savings": savings, "expenses": expenses}