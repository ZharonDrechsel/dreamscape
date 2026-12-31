
from datetime import datetime




class Computations:
    def __init__(self, file_manager):
        self.file_manager = file_manager
        #self.file_manager = file_manager
        # self.projected_income =  None #0.0 #self.total_projected_income()
        # self.differential = None # 0.0 # self.income_differential()
        # self.funds = None #0.0 #self.projected_funds()
        # self.income = None #0.0#self.current_income()
        # self.total_bills = None #0.0 #self.fixed_expenses()


    def initialize_computations(self):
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




    def maximum_savings(self):
        expenses = self.file_manager.calculate_monthly_expenses()
        expense_rate = self.file_manager.calculate_expense_rate()
        income = self.file_manager.calculate_current_income()

        savings_rate  = (income - expenses - income * (expense_rate) **2) / income * (1 - expense_rate)
        savings = savings_rate * income
        self.file_manager.expected_savings_var.set(savings)
        # self.display_expected_savings(savings)
        # return savings


        




    def due_date(self, day):
            today = datetime.now()
            next_due_date = datetime(today.year, today.month, int(day))
            if next_due_date < today:
                next_due_date = datetime(today.year, today.month + 1, int(day))
            return next_due_date
        

    # def monthly_expenses(self):
    #     values = []
    #     if self.file_manager.monthly_expense_widget:
    #         for key, value in self.file_manager.monthly_expense_widget.items():
    #             values.append(value)
    #     expenses = sum(values)
    #     return expenses
        

    def income_differential(self):

        projected_amounts = []
        actual_amounts = []
        print(self)
        for income in self.file_manager.monthly_incomes_widget:
            income['amount'] = float(income['amount'])
            projected_amounts.append(income['amount'])
            
        
        for amount in self.file_manager.actual_income_widget:
            amount = float(amount)
            actual_amounts.append(amount)
            
        income_differentials = []
        for projected, actual in zip(projected_amounts, actual_amounts):
            difference = round((actual - projected), 2)
            income_differentials.append(difference)
        
        return income_differentials


    def current_income(self):
            total = 0
            try:
                if self.file_manager.actual_income_widget:
                    for income in self.file_manager.actual_income_widget:
                        total+=float(income)
                else:
                    total = 0
            except Exception as e:
                print("error", e)
            print(total)

            return total
        



    def current_expenses(self):
        total = 0
        if self.file_manager.monthly_expense_widget:
            all_values = []
            for keys, values in self.file_manager.monthly_expense_widget.items():
                for  key, value in values.items():
                    if key == 'amount':
                        value = float(value)
                        all_values.append(value)
                        total = sum(all_values)
        else:
            total = 0

        return total

    #  calculates the amount lefte over after subtracting fixed bills from total income
    def projected_funds(self):
        projected_income = Computations.total_projected_income(self)
        bills = Computations.current_expenses(self)
        projected_funds = projected_income - bills
        return projected_funds

    # def total_projected_income(self):
    #     total = 0

    #     if self.file_manager.monthly_incomes_widget:
    #         for income in self.file_manager.monthly_incomes_widget:
    #             total += float(income['amount'])
    #     return total
    

    # def calculate_projected_funds(self):
    #     projected_income= self.calculate_total_projected_income()
    #     bills= self.calculate_monthly_bills()
    #     projected_funds = projected_income - bills
    #     self.budget = projected_funds
    #     return projected_income


    # def update_value(val):
    #     label.config(text=f"Allocated: {val}%")

    # def adjust_allocations(self):
    #     slider = tk.Scale(self.allocations_frame, from_=0, to=100, orient="horizontal", bg='steel blue',length=500)
    #     slider.grid(column = 0, row = 0, columnspan=6)
    #     self.allocations_frame.grid_columnconfigure(0, 1)

    #     # label = tk.Label(root, text="Allocated: 0%")
    #     # label.pack()


    def total_projected_income(self):
        total = 0

        if self.file_manager.monthly_incomes_widget:
            for income in self.file_manager.monthly_incomes_widget:
                total += float(income['amount'])
        return total

    # calculates the available funds for allocations by subtracting the monthly savings goal.
    def monthly_budget(self):
        funds = Computations.projected_funds(self)
        budget = float(funds) 
        return budget
    

    def test_calc(self, value):
        new = value + 5
   
        



