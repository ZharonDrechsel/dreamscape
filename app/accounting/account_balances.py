#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0
from dataclasses import dataclass

from account_manager import Accounts # type: ignore




@ dataclass
class Liabilities(Accounts):
    credit_cards:float = 0.0
    accounts_payable:float = 0.0
    short_term_loans:float = 0.0
    long_term_loans:float = 0.0
    unearned_fees:float = 0.0


    def update_liability_accounts(self, accounts_list):  ## this one updates the internal accounts instances from the main accounts
        for account in accounts_list:
            if account.account_type == 'liability' and account.account_name in self.__dict__:
                setattr(self, account.account_name, account.account_balance)

    
    def update_liability_balances(self, balance_dict):  ## for updating entries only.  Change the current name
        for key, value in balance_dict.items():
            if key in self.__dict__:
                setattr(self, key, value)

    
    def get_liability_accounts(self):
        my_liabilities = {
                            'credit_cards': self.credit_cards,
                            'accounts_payable': self.accounts_payable,
                            'short_term_loans': self.short_term_loans,
                            'long_term_loans': self.long_term_loans,
                            'unearned_fees': self.unearned_fees
                            

                        }
        return my_liabilities

    
    def __str__(self):
        return f"{self.credit_cards}, {self.accounts_payable}, {self.shortTerm_loans}, {self.longTerm_loans}, {self.unearned_fees}"
    
    
    def __iter__(self):
        return super().__iter__()



@ dataclass
class Assets(Accounts):
    cash:float=0.0
    checking:float=0.0
    savings:float=0.0    
    accounts_receivable:float=0.0
    supplies:float=0.0
    prepaid_insurance:float=0.0   
    equipment_office:float=0.0
    accumulated_depreciation_office:float=0.0
    vehicle:float=0.0
    accumulated_depreciation_vehicle:float = 0.0
    business:float=0.0


    def update_asset_accounts(self, accounts_list):
        for account in accounts_list:
            if account.account_type == 'asset' and account.account_name in self.__dict__:
                setattr(self, account.account_name, account.account_balance)
              

    def update_asset_balances(self, balance_dict):
        for key, value in balance_dict.items():
            if key in self.__dict__:
                setattr(self, key, value)


    def __setattr__(self, name, value):
        return super().__setattr__(name, value)
    
    # def __setattr__(self, name, value):
    #     if name in ['cash', 'investments', 'checking'] and isinstance(value, (int, float)):
    #         value = max(0.0, value)  # prevent negative assignment
    #     super().__setattr__(name, value)


    def get_account(self, new_transaction):
        if hasattr(self, new_transaction.account_name):
            getattr(self.account_name)

    
    def get_account_balance(self, account_type_balance: str) -> float:
        for account in self.accounts_transactions:
            if account.account_type == 'assets':
                assets = Assets()
                return account.account_balance
        return 0.0

    def get_asset_accounts(self):
        my_assets = {
                        'cash': self.cash,
                        'checking': self.checking,
                        'savings': self.savings,
                        'accounts_receivable': self.accounts_receivable,
                        'supplies': self.supplies,
                        'prepaid_insurance': self.prepaid_insurance,
                        'equipment_office': self.equipment_office,
                        'accumulated_depreciation_office': self.accumulated_depreciation_office,
                        'vehicle': self.vehicle,
                        'accumulated_depreciation_vehicle': self.accumulated_depreciation_vehicle,
                        'business': self.business
                        
        }
        return my_assets
    

    def calculate_total_assets(self):
        self.total_assets = (
        self.cash +
        self.accounts_receivable +
        self.supplies +
        self.prepaid_insurance +
        self.total_current_assets +
        self.office_equipment -
        self.less_accumulated_depreciation
        )

   

    def __iter__(self):
        return super().__iter__()
    
    def __str__(self):
       return( f"{self.cash}, {self.checking}, {self.savings}, {self.accounts_receivable}, {self.supplies}, "
        f"{self.prepaid_insurance}, {self.equipment_office}, {self.accumulated_depreciation_office}, "
        f"{self.vehicle}, {self.accumulated_depreciation_vehicle}")
    




@ dataclass 
class Equity(Accounts):
    common_stock:float = 0.0
    retained_earnings:float = 0.0
    net_income:float = 0.0


    def update_equity_accounts(self, accounts_list):
        for account in accounts_list:
            if account.account_type == 'equity' and account.account_name in self.__dict__:
                setattr(self, account.account_name,  account.account_balance)

    def update_equity_balances(self, balance_dict):
        for key, value in balance_dict.items():
            if key in self.__dict__:
                setattr(self, key, value)


    def get_equity_accounts(self):
        my_equity = {
                        'common_stock': self.common_stock,
                        'retained_earnings': self.retained_earnings,
                        'net_income': self.net_income
        }
        return my_equity

    def __iter__(self):
        return super().__iter__()

@ dataclass
class Expenses(Accounts):
    rent:float=0.0
    grocery:float=0.0
    internet:float=0.0
    phone:float=0.0
    insurance:float=0.0
    cable:float=0.0
    vehicle:float=0.0
    supplies:float=0.0
    depreciation_office:float=0.0
    depreciation_vehicle:float=0.0
    miscellaneous:float=0.0
    transportation:float=0.0


    def update_expense_accounts(self, accounts_list):
        for account in accounts_list:
            if account.account_type == 'expense' and account.account_name in self.__dict__:
                setattr(self, account.account_name, account.account_balance)

    def update_expense_balances(self, balance_dict):
        for key, value in balance_dict.items():
            if key in self.__dict__:
                setattr(self, key, value)



    def get_expense_accounts(self):
        my_expenses = {
                        'rent': self.rent,
                        'grocery': self.grocery,
                        'internet': self.internet,
                        'phone': self.phone,
                        'insurance': self.insurance,
                        'cable': self.cable,
                        'vehicle': self.vehicle,
                        'supplies': self.supplies,
                        'depreciation_office': self.depreciation_office,
                        'depreciation_vehicle': self.depreciation_vehicle,
                        'miscellaneous': self.miscellaneous, 
                        'transportation': self.transportation
        }
        return my_expenses

    def __iter__(self):
        return super().__iter__()

@ dataclass
class Income(Accounts):
    salary:float = 0.9
    other:float = 0.0


    def update_income_accounts(self, accounts_list):
        for account in accounts_list:
            if account.account_type == 'income' and account.account_name in self.__dict__:
                setattr(self, account.account_name, account.account_balance)

    def update_income_balances(self, balance_dict):
        for key, value in balance_dict.items():
            if key in self.__dict__:
                setattr(self, key, value)


    def get_income_accounts(self):
        my_income = {
                        'salary': self.salary,
                        'other': self.other
        }
        return my_income

    def __iter__(self):
        return super().__iter__()
