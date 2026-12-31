#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0

from dataclasses import dataclass
from typing import Dict, List
from datetime import date
import sqlite3

from account_manager import Accounts # type: ignore

class Transaction:

    """
    Handles individual and paired financial transactions with double-entry logic.

    Attributes:
    -----------
    transaction_number : int
        Unique identifier used as a composite key for paired transactions.

    transaction_type : str
        Type of transaction: deposit, withdrawal, transfer, etc.

    transaction_date : date
        Date the transaction was recorded.

    transaction_amount : float
        Monetary value of the transaction.

    transaction_classifier : str
        Indicates 'debit' or 'credit' role of the transaction in the ledger.

    description : str
        Human-readable summary of the transaction purpose.

    account_code : str
        Foreign key linking to a unique account identifier.

    account_number : int
        Foreign key to the account, used for lookup.

    transaction_ledger : list
        Container storing all transaction objects.

    next_transaction_number : int
        Used for generating sequential transaction identifiers.

    Methods:
    --------
    add_transaction(transaction) 
        Adds a new transaction to the ledger.

    generate_transaction_number()
        Returns the next available transaction number.

    process_transaction(primary, double_entry)
        Routes transaction logic based on type and classifier.

    calculate_debits_and_credits()
        Returns total debits and credits for current ledger state.

    __str__()
        Returns a formatted transaction summary.

    __iter__()
        Enables iteration over stored transactions.
    """
   
    _next_transaction_number = 1

    @classmethod
    def get_ntn(cls):
        print(cls.next_transaction_number)
    
    
    def __init__(self, transaction_number = 0, 
                 transaction_type = '', 
                 transaction_date = '', 
                 transaction_amount = 0., 
                 transaction_classifier = '',
                 description  = '', 
                 account_code = '', 
                 account_number = 0):

        self.transaction_number = transaction_number
        self.transaction_type = transaction_type
        self.transaction_date = transaction_date
        self.transaction_amount = transaction_amount
        self.transaction_classifier = transaction_classifier
        self.description = description
        self. account_code = account_code
        self.account_number = account_number
        #self.next_transaction_number = 1
        self.index = 0


    
    def generate_transaction_number(self):
        """
        Retreive the last transaction id number from the databas and 
        return the next value. 

        Returns
        ------
        next_transaction_number : int
            The next available transaction number (last recorded number + 1) 
        """
        conn = sqlite3.connect(r'C:\Users\zdrec\projects\FinanceApp\data\financial_data.db')
        c = conn.cursor()
        try:
            c.execute("SELECT MAX(transaction_number) FROM transactions")
            result = c.fetchone()
            last_number = result[0] if result and result[0] is not None else 0
        except Exception as e:
            print(f"Failed to fetch transaction number: {e}")
            last_number = 0
            #last_number = result[0] if result[0] is not None else 0
            
        next_transaction_number = last_number + 1
        return next_transaction_number
    

    
    
    # process a new added transaction
    # creates a cop of the original transaction and autogenerates double entry accounting
    def process_transaction(self, primary_transaction, double_entry_transaction):
        my_accounts = Accounts()
        amount=primary_transaction.transaction_amount
        primary_account_number = primary_transaction.account_number
        secondary_account_number = double_entry_transaction.account_number
     
        self.process_transaction_type(primary_transaction, double_entry_transaction)
        
        if primary_transaction.transaction_classifier == 'debit':
            my_accounts.debit_account_balance(primary_account_number, amount)
            my_accounts.credit_account_balance(secondary_account_number, amount)
        else:
            my_accounts.credit_account_balance(primary_account_number, amount)
            my_accounts.debit_account_balance(secondary_account_number,amount)

        self.add_transaction(primary_transaction)
        self.add_transaction(double_entry_transaction)
    
        
    
    def process_transaction_type(self, primary_transaction, double_entry_transaction):
        if primary_transaction.transaction_type.lower() == 'deposit' or primary_transaction.transaction_type.lower() == 'cash_received':
            primary_transaction.transaction_classifier = 'debit'
            double_entry_transaction.transaction_classifier = 'credit'
        else:
            primary_transaction.transaction_classifier = 'credit'
            double_entry_transaction.transaction_classifier = 'debit'

