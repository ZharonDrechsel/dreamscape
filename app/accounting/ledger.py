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
from ..gui.ritualUI import vocabulary as vocab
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
    
    def _add_allocation(self, allocation):
        new_allocations = []
        if not self.file_cabinet.budget_folder['allocations']:
            new_allocations.append(allocation)
            self.file_cabinet.budget_folder['allocations'] = new_allocations
            return
        self.file_cabinet.budget_folder['allocations'].append(allocation)
        self._save_allocations()
    
    def _save_allocations(self):
        if self.file_cabinet.budget_folder['allocations']:
            statements.write_allocations_db(self.file_cabinet.budget_folder['allocations'])

    def _add_spending_category(self, category):
        new_cetegory = []
        if not self.file_cabinet.budget_folder['spending_category']:
            new_cetegory.append(category)
            self.file_cabinet.budget_folder['spending_category'] = new_cetegory
            return
        self.file_cabinet.budget_folder['spending_category'].append(category)
        
    
    def _save_spending_categories(self):
        if self.file_cabinet.budget_folder['spending_category']:
            statements.write_categories_db(self.file_cabinet.budget_folder['spending_category'])



    def get_double_entry(self):
        for i, transaction in enumerate(self.file_cabinet.transactions_folder['transactions']):
            if transaction.is_primary ==0:
                self.double_entry_transactions.append(transaction)
        return self.double_entry_transactions

    def update_ledger(self):
        self._save_accounts_ledger()  
        self._save_transaction_ledger()
        self.update_display_data()
        # self.file_cabinet.refresh_transaction_cache(last_date=self.file_cabinet.transactions_folder['earliest_loaded_date'])

    def update_display_data(self):
        self.file_cabinet.load_general_ledger()
        transactions = self.file_cabinet.transactions_folder['primary_transactions']
        if len(transactions) >= 50:
            self.file_cabinet.transactions_folder['end_of_data'] = False
        else:
            self.file_cabinet.transactions_folder['end_of_data'] = True
        
        self.file_cabinet.income_folder["income"] = statements.load_income_db()
        self.build_sectioned_rows()

    def _save_accounts_ledger(self):
        statements.write_accounts_db(self.file_cabinet.accounts_folder['accounts'])

    def set_goal(self, goal_info : dict):
        self.file_cabinet.budget_folder['monthly_goal'] = goal_info

    def _save_goal(self):
        statements.save_goal_to_file(self.file_cabinet.budget_folder['monthly_goal'])

    def _add_primary_transaction(self, transaction):
        self.file_cabinet.transactions_folder['primary_transactions'].insert(0, transaction)
    

    def _add_double_entry_transaction(self, transaction):
        self.file_cabinet.transactions_folder['double_entry'].append(transaction)
 
    def _save_transaction_ledger(self):
        statements.write_transactions_to_db(self.file_cabinet.transactions_folder['primary_transactions'], primary = 1)
        statements.write_transactions_to_db(self.file_cabinet.transactions_folder['double_entry'], primary = 0)
        # self.refresh_transaction_display()

    def _save_bills(self, data: dict):
        if data:
            statements.save_fixed_expenses(data)

    def _add_expenses(self, expense):
        self.file_cabinet.expenses_folder['monthly_bills'].append(expense)
        statements.write_expense_db(self.file_cabinet.expenses_folder['monthly_bills'])

    def access_transactions(self):
        return self.file_cabinet.transactions_folder.get("primary_transactions", [])
    
    def access_accounts(self):
        return self.file_cabinet.accounts_folder.get("accounts", [])
    
    def access_spending_categories(self):
        return self.file_cabinet.budget_folder.get("spending_category", [])
    
    def access_allocations(self):
        return self.file_cabinet.budget_folder.get("allocations", [])

    def update_transactions_folder(self, file, transaction, secondary):
        self._add_primary_transaction(transaction)
        self._add_double_entry_transaction(secondary)
        self._save_transaction_ledger()

    def update_budgeting_folder(self, item):
        self._add_spending_category(item)
        self._save_spending_categories()

    def _save_incomes(self):
        statements.write_income_db(self.file_cabinet.income_folder['income'])


    def update_income_folder(self, item):
        self._add_income(item)

    def _add_income(self, income):
        self.file_cabinet.income_folder['income'].append(income) 

    def get_last_transaction_date(self):
        if self.file_cabinet.transactions_folder['earliest_transaction_date']:
            return self.file_cabinet.transactions_folder['earliest_transaction_date']

    def get_end_of_data(self):
        return self.file_cabinet.transactions_folder['end_of_data']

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
        accounts = self.file_cabinet.accounts_folder['accounts']
        if not accounts:
            return
        
        account_types = []
        acc_transactions = {}
        for account in accounts:
            if account.account_type not in account_types:
                account_types.append(account.account_type)
            else:
                continue
        if account_types:
            for name in account_types:
                acc_transactions[name] = [acc for acc in self.file_cabinet.accounts_folder['accounts'] if acc.account_type == name]

        self.account_transactions = acc_transactions


    def build_sectioned_rows(self):
        txns = self.file_cabinet.transactions_folder['primary_transactions']
        if not txns:
            return

        current_date = None

        for txn in txns:
            txn_date = txn.transaction_date  # date object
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

    def refresh_transaction_display_data(self):
        self.build_sectioned_rows()


    def open_file_cabinet(self):
        self.file_cabinet.load_general_ledger()
        self.file_cabinet.load_cash_flow()
        self.build_sectioned_rows()
        self.get_account_transactions()
        self.file_cabinet.create_library()
        self.files_opened = True

    def set_projected_file(self):
        projections = {}
        if self.file_cabinet.income_folder['income']:
            for income in self.file_cabinet.income_folder['income']:
                if income.occurrences:
                    for proj, value in income.occurrences.items():
                        projections[proj] = value


    def build_data_structures(self, structure, files, section, field, fallback, secondary = None):
        folder = getattr(self.file_cabinet, f"{files}_folder")
        data = folder[section]
        if isinstance(structure, list):
            for item in data:
                structure.append(getattr(item, field, fallback))
            return structure
        elif isinstance(structure, dict):
            for item in data:
                structure[getattr(item, field, fallback)] = getattr(item, secondary, fallback) if secondary else fallback
            return structure
 

    
    class FileCabinet:
    
        def __init__(self):

            self.end_of_transactions = True
            self.library = []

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
                "goals": [],
                "allocations": [],
                "adjusted_allocations": [],
                "projected_incomes": {},
                "spending_category" : [],
                "differential": 0,
                "funds": 0
            }
            self.system_folder = {
                "settings": None,
                "monthly_update_flag": None
            }

        def load_general_ledger(self):
            '''
            Load all records from the database and return a FileCabinet instance containing the data.
            '''
            self.accounts_folder['accounts'] = statements.load_accounts_db()
            self.transactions_folder['primary_transactions'], self.transactions_folder['earliest_transaction_date'] = statements.load_transactions_db()
            
            if len(self.transactions_folder['primary_transactions']) >= 50:
                self.end_of_transactions = False
   
            self.transactions_folder['double_entry'], valid_date = statements.load_transactions_db(primary=0)



        def load_cash_flow(self):           
            self.expenses_folder['monthly_bills'] = statements.load_expense_db()
            self.income_folder['income'] = statements.load_income_db()
            self.budget_folder['goals'] = statements.load_goal_from_file()         
            self.budget_folder['spending_category'] = statements.load_categories_db()




        def create_library(self):
            library = {}
            for folder, field in vocab.SEARCHABLE_FIELDS.items():
                folder_files = None
                folder_files = getattr(self, f"{folder}_folder") 

                if folder_files:
                    target_fields = vocab.SEARCHABLE_FIELDS.get(folder, [])
                    folder_names = vocab.TARGET_FOLDERS.get(folder, [])

                    for field in target_fields:
                        field_values = []
                        for folder_name in folder_names:
                            folder = folder_files[folder_name]
                            values = [getattr(item, field) for item in folder]                          
                            values = [t for t in values if isinstance(t, str)]
                            field_values.extend(value for value in values if value not in field_values)                      
                            library[field] = field_values
            self.library = library
                    

                    

class Visibility(Enum):
    PERSONAL = 1
    BUSINESS = 2
    BOTH = 3
