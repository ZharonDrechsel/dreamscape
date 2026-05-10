#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0

from dataclasses import dataclass
from typing import Dict, List
import statements
from datetime import date
import sqlite3



class Accounts:
    def __init__(self,account_number = 0, 
                 account_name = '', 
                 account_code = '', 
                 account_type = '', 
                 account_balance = 0.):
        
        self.account_number = account_number
        self.account_name = account_name
        self.account_code = account_code
        self.account_type = account_type
        self.account_balance = account_balance
        # accounts_list = []
        # account_transactions:Dict[str, List[Transactions]] = field(default_factory=dict)


    def update_main_classes(self, accounts_list, assets, liabilities, equity, income, expenses):
        for account in accounts_list:
            print(account.account_name)
            if hasattr(assets, account.account_name):
                setattr(assets, account.account_name, account.account_balance)
            elif hasattr(liabilities, account.account_name):
                setattr(liabilities, account.account_name, account.account_balance)
            elif hasattr(equity, account.account_name):
                setattr(equity, account.account_name, account.account_balance)
            elif hasattr(income, account.account_name):
                setattr(income, account.account_name, account.account_balance)
            elif hasattr(expenses, account.account_name):
                setattr(expenses, account.account_name, account.account_balance)                


    
    def generate_accounts_instance(self, account_classifier):
        if account_classifier == 'asset':
            accounts_instance = Assets()
        elif account_classifier == 'liability':
            accounts_instance = Liabilities()
        elif account_classifier == 'equity':
            accounts_instance = Equity()
        elif account_classifier == 'income':
            accounts_instance = Income()
        elif account_classifier == 'expense':
            accounts_instance = Expenses()
        else:
            accounts_instance = None  # Handle unknown account types
        return accounts_instance
    
    
    
    def get_account_info(self, identifier, by_name = True):
        account = None
        for account_object in self.accounts_list:
            if by_name and account_object.account_name == identifier:
                account = account_object
                account_name = account.account_name
                account_code = account.account_code
                account_number = account.account_number
            elif not by_name and account_object.account_code == identifier:
                account = account_object
                account_name = account.account_name
                account_code = account.account_code
                account_number = account.account_number
            elif not by_name and account_object.account_number == identifier:
                account = account_object
                account_name = account.account_name
                account_code = account.account_code
                account_number = account.account_number               
        if not account:
            return  # Handle the case where the account is not found
        return account_name, account_code, account_number

    
    def get_account(self, identifier, by_name = True):
        #account = None
        for account_object in self.accounts_list:
            if by_name and account_object.account_name == identifier.lower():
                account = account_object
                return account
            elif not by_name and account_object.account_code == identifier:
                account = account_object
                return account
            elif not by_name and account_object.account_number == identifier:
                account = account_object
                return account
        # return account
    
    
    
    def credit_account_balance(self, account_number, transaction_amount):
        account = self.get_account(account_number, by_name = False)
        account_name = account.account_name
        amount = float(transaction_amount)
     
        balance_sheet = BalanceSheet()
        if balance_sheet.is_asset_account(account_name) or balance_sheet.is_expense_account(account_name):
            account.account_balance -= amount
        else:
            account.account_balance += amount
        
            

    
    
    def debit_account_balance(self, account_number, transaction_amount): 
        account = self.get_account(account_number, by_name = False)
        account_name = account.account_name
        amount = float(transaction_amount)
  
        balance_sheet = BalanceSheet()
        if balance_sheet.is_asset_account(account_name) or balance_sheet.is_expense_account(account_name):
                account.account_balance += amount
        else:
            account.account_balance -= amount    
    
    
 
    
    def generate_account_transactions(self, code):
        accounts_transactions_list = []
        for account in self.accounts_list:
            account_number = account.account_number
        
            for transaction in Transactions.transactions_ledger:
                if transaction.account_code == code:
                    accounts_transactions_list.append(transaction)
        self.account_transactions = {code: accounts_transactions_list}
        return self.account_transactions


   
    def get_account_balance(self, account_name: str) -> float:
        for account in self.accounts:
            if account.account_name == account_name:
                return account.account_balance
        return 0.0

    
    def view_account_transactions(self, my_account):
        self.account_transactions[my_account] = [
            transaction for transaction in Transactions.transactions_ledger
            if transaction.account_code == my_account
        ]
   

    def update_accounts(self, account):
        self.accounts_list.append(account)

    def update_account_balances(self, accounts_dict):
        for account in self.accounts_list:
            if account.account_name in accounts_dict:
                account.account_balance = accounts_dict[account.account_name]
               

    
    
    
    
    def view_account(self):
        for account in self.transactions:
            print(account)


    def __str__(self):
        values =  f"{self.account_number or ''}{self.account_name or ''}{self.account_type or ''}{self.account_balance or ''}"
        return values

    def __iter__(self):
        for index, account in self.accounts:
            yield account

