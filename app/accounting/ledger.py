#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0

from . import statements as statements # type: ignore
from typing import Dict, List
from enum import Enum
from datetime import date, timedelta

class Ledger:
    '''
        Ledger class stores all transactions and accounts centrally and accessed through the program.  
        Saves and lods files to and from the database.
        It is used to manage the financial records of the system.
        
    '''


    flies_set = bool
    def __init__(self):
        """
        Parameters
        ---------
        system_records : class
            Main file manaagement class for shaared access
        Attributes
        --------
            self.system_records : System records class instance
                limit : int
                    pagination limit for transaction display
                offset : int
                    pagination offset for transaction display
                transaction_ledger : list
                    Stores ledger entries.
                debit_ledger : list
                    Stores debit entries.
                credit_ledger : list
                    Stores credit entries.
                transaction_cache : list
                    Cache for transactions.
                account_ledger : list
                    Stores a list of accounts.
                account_cache : list
                    Cache for accounts.
            """
        # self.mode = mode
        self.file_cabinet = self.FileCabinet()
        self.limit = 25
        self.offset = 0
        
        self._transaction_cache = []
        self.primary_transactions = []
        self.double_entry_transactions = []
        self.display_transactions = []
        
        self.account_transactions: Dict[str, List] = {}
        self.account_classes = {}
        self.account_balances = {}
        
    def get_primary(self):
        return self.file_cabinet.transactions_folder['primary_transactions']

        # return self.primary_transactions
    
    def get_all_expenses(self):
        amounts = []
        if self.file_cabinet.expenses_folder['monthly_bills']:
            for expense in self.file_cabinet.expenses_folder['monthly_bills']:
                amounts.append(expense.payment)
        return amounts
    

    def get_all_incomes(self):
        amounts = []
        if self.file_cabinet.income_folder['income']:
            for income in self.file_cabinet.income_folder['income']:
                amounts.append(income.net_amount)
        return amounts
    
    def add_allocation(self, allocation):
        new_allocations = []
        if not self.file_cabinet.budget_folder['allocations']:
            new_allocations.append(allocation)
            self.file_cabinet.budget_folder['allocations'] = new_allocations
            return
        self.file_cabinet.budget_folder['allocations'].append(allocation)

    def save_allocations(self):
        if self.file_cabinet.budget_folder['allocations']:
            statements.save_allocations_to_file(self.file_cabinet.budget_folder['allocations'])

    def get_double_entry(self):
        for i, transaction in enumerate(self.file_cabinet.transactions_folder['transactions']):
            if transaction.is_primary ==0:
                self.double_entry_transactions.append(transaction)
        return self.double_entry_transactions

    def update_ledger(self):
        self.save_accounts_ledger()  
        self.save_transaction_ledger()
        self.update_display_data()
        # self.file_cabinet.refresh_transaction_cache(last_date=self.file_cabinet.transactions_folder['earliest_loaded_date'])

    def update_display_data(self):
        self.file_cabinet.transactions_folder['primary_transactions'], self.file_cabinet.transactions_folder['earliest_transaction_date'] = statements.load_transactions_db()
        if len(self.file_cabinet.transactions_folder['primary_transactions']) >= 50:
            self.file_cabinet.transactions_folder['end_of_data'] = False
        else:
            self.file_cabinet.transactions_folder['end_of_data'] = True
        self.file_cabinet.income_folder["income"] = statements.load_income_db()
        self.display_transactions = []
        self.build_sectioned_rows()

    def save_accounts_ledger(self):
        statements.write_accounts_db(self.file_cabinet.accounts_folder['accounts'])

    def set_goal(self, goal_info : dict):
        self.file_cabinet.budget_folder['monthly_goal'] = goal_info

    def save_goal(self):
        statements.save_goal_to_file(self.file_cabinet.budget_folder['monthly_goal'])

    def add_primary_transaction(self, transaction):
        self.file_cabinet.transactions_folder['primary_transactions'].insert(0, transaction)
    
        # self.file_cabinet.transactions_folder['double_entry'].append(transaction)

    def add_double_entry_transaction(self, transaction):
        self.file_cabinet.transactions_folder['double_entry'].append(transaction)
 
    def save_transaction_ledger(self):
        statements.write_transactions_to_db(self.file_cabinet.transactions_folder['primary_transactions'], primary = 1)
        statements.write_transactions_to_db(self.file_cabinet.transactions_folder['double_entry'], primary = 0)
        # self.refresh_transaction_display()

    def save_bills(self, data: dict):
        if data:
            statements.save_fixed_expenses(data)


    def add_expenses(self, expense):
        self.file_cabinet.expenses_folder['monthly_bills'].append(expense)
        statements.write_expense_db(self.file_cabinet.expenses_folder['monthly_bills'])


    def add_income(self, income):
        self.file_cabinet.income_folder['income'].append(income) 
        statements.write_income_db(self.file_cabinet.income_folder['income'])

    def get_last_transaction_date(self):
        if self.file_cabinet.transactions_folder['earliest_transaction_date']:
            return self.file_cabinet.transactions_folder['earliest_transaction_date']


    def get_account_balances(self):
        balances = {}
        accounts = self.file_cabinet.accounts_folder['accounts']
        if accounts:
            for account in accounts:
                balances[account.account_name] = account.account_balance

        return balances

    def get_activity(self):
        pass
   


    def get_account_transactions(self):
        account_types = []
        acc_transactions = {}
        if self.file_cabinet.accounts_folder['accounts']:
            for account in self.file_cabinet.accounts_folder['accounts']:
                if account.account_type not in account_types:
                    account_types.append(account.account_type)
                else:
                    continue

            if account_types:
                for name in account_types:
                    acc_transactions[name] = [acc for acc in self.file_cabinet.accounts_folder['accounts'] if acc.account_type == name]

            self.account_transactions = acc_transactions


    # def build_sectioned_rows(self):

    #     current_date = date.today()
    #     if self.primary_transactions:
    #         for txn in self.primary_transactions:
    #             date_str = txn.transaction_date.strftime("%Y-%m-%d")

    #         if date_str != current_date:
    #             self.display_transactions.append({"type": "header", "date": date_str})
    #             current_date = date_str

    #         self.display_transactions.append({"type": "txn", "txn": txn})

    def build_sectioned_rows(self):
        txns = self.file_cabinet.transactions_folder['primary_transactions']
        if not txns:
            return

        # Correct initialization
        current_date = None

        for txn in txns:
            txn_date = txn.transaction_date  # date object
            check_date = txn_date + timedelta(days=1)
            if current_date is None or txn_date != current_date:
                # Only convert to string when storing
                self.display_transactions.append({
                    "type": "header",
                    "date": txn_date.strftime("%Y-%m-%d")
                })
                current_date = txn_date

            self.display_transactions.append({
                "type": "txn",
                "txn": txn
            })

    def refresh_transaction_display__data(self):
        # if self.file_cabinet.transactions_folder['cache']: 
        #     for i, txn in self.file_cabinet.transactions_folder['cache']:
        #         self.display_transactions.insert(i, txn)
        #     self.build_sectioned_rows()
        # last = self.get_last_transaction_date()
        # self.file_cabinet.refresh_transaction_cache(last_date=last)
        self.build_sectioned_rows()


    def open_file_cabinet(self):
        self.file_cabinet.load_records()
        self.build_sectioned_rows()
        self.get_account_transactions()
        self.files_opened = True
    
    class FileCabinet:
    
        def __init__(self):

            self.user_profile_folder = {
                "preferences": None,
                "version": None

            }
            
            self.financials_folder = {
                "financial_statement": None,
                "income_statement": None,
                "balance_sheet": None,
                "stockholders_equity": None
            }

            self.transactions_folder = {
                "primary_transactions": None,
                "double_entry": None,
                "cache": None, 
                "earliest_transaction_date": None,
                "cache_date": None,
                "end_of_data": False
            }

            self.accounts_folder = {
                "accounts": None
            }

            self.structure_folder = {
                "assets": None,
                "liabilities": None,
                "equity": None
            }

            self.structure_folder = {
                "assets": None,
                "liabilities": None,
                "equity": None
            }
            
            self.income_folder = {
                "income": None,
                "projected_income": None

            }

            self.expenses_folder = {
                "expenses": None,
                "monthly_bills":  []

            }

            self.budget_folder = {
                "monthly_goal": {},
                "allocations": [],
                "adjusted_allocations": [],
                "differential": 0,
                "funds": 0
            }
            self.system_folder = {
                "settings": None,
                "monthly_update_flag": None
            }

        def load_records(self):
            '''
            Load all records from the database and return a FileCabinet instance containing the data.
            '''
            
            self.transactions_folder['primary_transactions'], self.transactions_folder['earliest_transaction_date'] = statements.load_transactions_db()
            if len(self.transactions_folder['primary_transactions']) < 50:
                self.transactions_folder['end_of_data'] = True
            # if not self.transactions_folder['end_of_data']:
            #     self.transactions_folder['cache'], cache_date= statements.load_transactions_db(starting_date=self.transactions_folder['earliest_transaction_date'])
            # if self.transactions_folder['cache']:
            #     self.transactions_folder['cache_date'] = cache_date
            # if self.transactions_folder['earliest_transaction_date']:
            #     self.refresh_transaction_cache(self.transactions_folder['earliest_transaction_date'])
            self.transactions_folder['double_entry'], valid_date = statements.load_transactions_db(primary=0)
            self.accounts_folder['accounts'] = statements.load_accounts_db()
            self.expenses_folder['monthly_bills'] = statements.load_expense_db()
            self.income_folder['income'] = statements.load_income_db()
            self.budget_folder['monthly_goal'] = statements.load_goal_from_file()
            
            self.budget_folder['allocations'] = statements.load_allocations_from_file()


    

        # def refresh_transaction_cache(self, last_date):
        #     if self.transactions_folder['cache']:
        #         for  index, tnx in self.transactions_folder['cache']:
        #             new = self.transactions_folder['cache'].pop(index)
        #             self.transactions_folder['primary_transactions'].append(new)
        #     self.transactions_folder['cache'], self.transactions_folder['earliest_loaded_date'] = statements.load_transactions_db(starting_date=last_date)
        # def refresh_transaction_cache(self, last_date):
        #     # 1. If cache has items, append them to primary list
        #     if not self.transactions_folder['cache']: 
        #         return # nothing left to load
        #     # if self.transactions_folder['cache']:
        #     for txn in self.transactions_folder['cache']:
        #         self.transactions_folder['primary_transactions'].append(txn)

        #     # update earliest_loaded_date from the last appended txn
        #     self.transactions_folder['earliest_loaded_date'] = self.transactions_folder['cache'][-1].transaction_date

        #     # clear cache
        #     self.transactions_folder['cache'] = []

        # # 2. Load next 50 into cache
        #     self.transactions_folder['cache'], self.transactions_folder['cache_date'] = statements.load_transactions_db(
        #     starting_date=last_date
        # )
        # def refresh_transaction_cache(self, last_date):
            
        #     self.transactions_folder['primary_transactions'], self.transactions_folder['earliest_loaded_date'] = statements.load_transactions_db(
        #         starting_date=last_date)

        #         self.transactions_folder['earliest_loaded_date'] = self.transactions_folder['cache'][-1].transaction_date
        #         self.transactions_folder['cache'] = []

        #     # 2. Load next 50 into cache - OUTSIDE the if block
        #     self.transactions_folder['cache'], self.transactions_folder['cache_date'] = statements.load_transactions_db(
        #         starting_date=last_date
        #     )
class Visibility(Enum):
    PERSONAL = 1
    BUSINESS = 2
    BOTH = 3
