#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt

from datetime import timedelta, date
from calendar import monthrange
from dataclasses import dataclass, field
from typing import Optional
# import computations as comp
from typing import Dict, List
import inspect 
import copy
# from ..accounting import computations as comp
from datetime import date, datetime, time, timedelta
import sqlite3
from .. import semantics as prep
from ..logistics import Logistics
from ..response import HumanResources
from ..response import SystemResponse
from . import accounting_responses
from ..gui.ritualUI.coordinator import Coordinator
ACCOUNT_PAIRS = { 
    "grocery": ''
}
class Accounting:
    """ 
    Accounting Module to handle all transactions and occurances, double entry and statements.
    
    Attributes 
    ----------
        data_streat : class
            access to files and data

        _next_transaction_number : int
            tracks the next transaction occurance

    """

    _next_transaction_number = 1
    _processor = {} 
    # @classmethod
    # def get_ntn(cls):
    #     print(cls._next_transaction_number)
    
    def __init__(self, data_stream = None):


        self.data_stream = data_stream
        self.ledger = self.data_stream.file_manager
        self.data_stream.request.connect(self.process_requesst)
        self.data_stream.follow_up.connect(self.get_follow_up)
        self.data_stream.finalize.connect(self.finalize_job)
        self.logistics = Logistics(data_stream=self.data_stream)
        
        self._new_expense_id = 1001
        self._new_income_id = 1

        self.account_acctions  = ['update_balances', 'add_transaction', 'get_account_info', 'get_account', 'credit_account_balance', 'debit_account_balance']
        self.transaction_actions = ['process_transaction', 'process_transaction_type', '_generate_transaction']
        self.VALID_TRANSACTION_TYPES = ['purchase', 'transfer', 'payment', 'income', 'deposit', 'withdrawal', 'refund', 'interest', 'fee', 'cash_received']
        self.RECURRENCE_INTERVALS = ['monthly', 'weekly', 'bi-monthly', 'quarterly', 'bi-weekly', 'variable']
        self.primary_account = 'checking'
        
        self.balance_sheet = BalanceSheet()
        self.accounting_coordinator = Coordinator(accounting_responses)

        self.get_financial_health()




    # ((((((((((((((((((((((((((  DEPARTMENT OPERATIONS  ))))))))))))))))))))))))))




    def process_requesst(self, request_form):

        """
        Receives data from  request signal and applies related functions for processing

        Parameters
        ---------
        request_form: dict
            data dictionary from entry form or commmand control.
        """

        print()
        print(f"SOURCE -- {__name__}  method -- prepare_transaction_data")
        # print("routing")
        # print(request_form['routing'])
        # try:
        #     key = next(iter(request_form['routing']))
        #     package = request_form['routing'][key]
        #     request = f"{package['command']}_{package['target']}"
        #     data = request_form['data'] if 'data' in request_form else None
        # except KeyError:
        #     request = next(iter(request_form))
        #     data = request_form[request]
        request = request_form["request"]
        data = request_form["data"]
        print("found routing")
        print(request)
        print("found data")
        print(data)
        # package = request_form['routing'][key]
        # print(package)
        # function name i.e 'create_transactions
        # request = f"{package['command']}_{package['target']}"
        # # data dictionary
        # data = request_form['data'] if 'data' in request_form else None
         
        if not request or not data:
            print(f"Source:  {self}  method process_request")
            print("cannot process without valide data or intent")
            return

        if request == 'update_bills':            
            self.update_bills(data)
            return

        if request == 'create_transactions':
            self._prepare_transaction_data(data)
            return

        if request == 'create_income':
            self.generate_income(data)
            return
        
        if request in ['revise_accounts']:
            print("updating the balances,,,,,")
            self.update_account(data)


    def _generate_transaction_number(self, db_path = r'C:\Users\zdrec\projects\fin_app\app\accounting\ledger.db'):
            """
            Retreive the last transaction id number from the databas and 
            return the next value. 

            Returns
            ------
            next_transaction_number : int
                The next available transaction number (last recorded number + 1) 
            """

            conn = sqlite3.connect(db_path)
            c = conn.cursor()
            try:
                c.execute("SELECT MAX(transaction_number) FROM transactions")
                result = c.fetchone()
                last_number = result[0] if result and result[0] is not None else 0
            except Exception as e:
                print(f"Failed to fetch transaction number: {e}")
                last_number = 0
                
            self._next_transaction_number = last_number + 1



    def generate_income_id(self, db_path = r'C:\Users\zdrec\projects\fin_app\app\accounting\ledger.db'):
        """
        Retreive the last transaction id number from the databas and 
        return the next value. 

        Returns
        ------
        next_transaction_number : int
            The next available transaction number (last recorded number + 1) 
        """

        conn = sqlite3.connect(db_path)
        c = conn.cursor()
        try:
            c.execute("SELECT MAX(income_id) FROM income_source")
            result = c.fetchone()
            last_number = result[0] if result and result[0] is not None else 0
        except Exception as e:
            print(f"Failed to fetch transaction number: {e}")
            last_number = 0
            
        self._new_income_id = last_number + 1



    def generate_expense_id(self, db_path = r'C:\Users\zdrec\projects\fin_app\app\accounting\ledger.db'):
        """
        Retreive the last transaction id number from the databas and 
        return the next value. 

        Returns
        ------
        next_transaction_number : int
            The next available transaction number (last recorded number + 1) 
        """

        conn = sqlite3.connect(db_path)
        c = conn.cursor()
        try:
            c.execute("SELECT MAX(identifier) FROM bills")
            result = c.fetchone()
            last_number = result[0] if result and result[0] is not None else 0
        except Exception as e:
            last_number = 0
            
        self._new_expense_id = last_number + 1




    # ((((((((((((((((((    ACCOUNT MANAGEMENT  ))))))))))))))))))




    def get_account_info(self, identifier, by_name = True):

        """
        Parameters
        ----------
        identifier : int or str
            unique identifier - account name or account code or account number
         by_name : bool
            default search by_name = True

        Returns
        ------
        (name, code OR name, number OR code, number): tuple or return
            account informatino or fail message
                
        """
        account = None
        for account_object in self.ledger.file_cabinet.accounts_folder['accounts']:
            if by_name and account_object.account_name == identifier:
                account = account_object
                account_code = account.account_code
                account_number = account.account_number
                return account_code, account_number
            elif not by_name and account_object.account_code == identifier:
                account = account_object
                account_name = account.account_name
                account_number = account.account_number
                return account_name, account_number
            elif not by_name and account_object.account_number == identifier:
                account = account_object
                account_name = account.account_name
                account_code = account.account_code
                return account_name, account_code  
                        
        self.data_stream.fail_update(message="The account was not found\nPlease check the account name and try again") 
        return
        

    
    def get_account(self, identifier, by_name = True):
        """
        Retrieve and account object by name or by account code or by account number

        Parameters
        ----------
        identifier : int or str
            unique identifier - account name or account code or account number
         by_name : bool
            default search by_name = True

        Returns
        ------
        account : class object
            account object for provided account identifier
        
          """
        for account_object in self.ledger.file_cabinet.accounts_folder['accounts']:
            if by_name and account_object.account_name == identifier.lower():
                account = account_object
                return account
            elif not by_name and account_object.account_code == identifier:
                account = account_object
                return account
            elif not by_name and account_object.account_number == identifier:
                account = account_object
                return account
        self.data_stream.fail_update(message="The account was not found\nPlease check the account name and try again") 
        return
    
    
    def update_account(self, info: dict):
        """
        Updates account balances only. Can handle one or multiple accounts

        Parameters
        ---------
            info: dict
                data dictionary containing lists of values

        """

        if not info['account_name'] or not info['float_value']:
            print("No accounts provided to update")
            return
        
        # matches names and amounts (assumes key: value pais)
        pairs = list(zip(info['account_name'], info['float_value']))
        name = None
        amount = None
        for i, (key, value) in enumerate(pairs):
            for account in self.ledger.file_cabinet.accounts_folder['accounts']:
                if account.account_name == key:
                    name = key
                    amount = value
                    account.account_balance = float(value) 
        if name and amount:
            message =f"Your {name} account has been changed to {amount}"
        else:
            message = "An account has been updated"

        self.ledger.save_accounts_ledger()
        self.data_stream.update_data()
        self.data_stream.finalize_update(notification = message)
    


    def credit_account_balance(self, account_number, transaction_amount):
        """
        Credits asset accounts with subtraction and all other accounts added amount

        Parameters
        ---------
            account_number: int
                integer account number
            transaction_amount: float
                float value account balance

        """
        account = self.get_account(account_number, by_name = False)
        account_name = account.account_name
        amount = transaction_amount
        balance_sheet = BalanceSheet()
        if balance_sheet.is_asset_account(account_name) or balance_sheet.is_expense_account(account_name):
            account.account_balance -= amount
        else:
            account.account_balance += amount
        
    
    
    def debit_account_balance(self, account_number, transaction_amount): 
        """
        Debits appropriate account balances by adding or subtracting value

        Parameters
        ---------
        account_number: int
            provided integer account number

        transaction_amount: float
            float amount to update account
        """
        account = self.get_account(account_number, by_name = False)
        account_name = account.account_name
        amount = transaction_amount
        balance_sheet = BalanceSheet()
        if balance_sheet.is_asset_account(account_name) or balance_sheet.is_expense_account(account_name):
                account.account_balance += amount
                
        else:
            account.account_balance -= amount    




    # (((((((((((((((((((((((((((((     CASH FLOW DEPARTMENT    )))))))))))))))))))))))))))))




    
    def validate_cash_flow(self, data, source = None):
        if not isinstance(data, dict):
            self.data_stream.fail_update()
            return
        
        unlocked = {}

        for k, v in data.items():
            value = prep.validate_context(data, folder = k, index = 0)
            unlocked[k] = value

        if 'recurrance' in unlocked:
            if unlocked['recurrance'].lower() not in self.RECURRENCE_INTERVALS:
                pass
            if unlocked['recurrance'].lower() in ["yes", "true", "correct", "yep", "recurring", "recurrance"]:
                unlocked["is_recurring"] = True
            else:
                unlocked["is_recurring"] = False

        try:
            income_date = datetime.strptime(unlocked["date"], "%m/%d/%Y" ).date()
        except ValueError:
            print("not a valid date")
            self.data_stream.send_notification("Needs a valid date to process")
            return
        
        unlocked["date"] = income_date
        net, check = prep.float_context(unlocked['net_amount']) if 'net_amount' in unlocked else None, False
        gross, gross_check = prep.float_context(unlocked['gross_amount']) if 'gross_amount' in unlocked else None, False
        
        print("printing net and grose amounts")
        print(f"Net:  {net} {type(net)}")
        print(f"gross {gross} {type(gross)}")
        print(income_date)
        if not net[1] or not gross[1]:
            pass
            # send information request
        
        unlocked["net_amount"] = net[0]
        unlocked["gross_amount"] = gross[0]

        return unlocked


    def generate_income(self, data : dict):

    
        
        print()
        print(f"SOURCE:  {__name__}  method:  generate_income")
        print(data)
        
        self.generate_income_id()
        today = date.today()
        
        print(f"income id {self._new_income_id}")

        unlocked = self.validate_cash_flow(data, source = 'income')
        

        new_income = IncomeSource(income_id=self._new_income_id,
                                    source = unlocked["source"], 
                                    classification = unlocked['account_type'] if 'account_type' in unlocked else None,
                                    gross_amount = unlocked["gross_amount"],
                                    net_amount = unlocked['net_amount'],
                                    tax_amount = unlocked['gross_amount'] - unlocked["net_amount"],
                                    next_occurrence = unlocked["date"],
                                    payment_method = unlocked['payment_method'] if 'payment_method' in unlocked else None,
                                    recurrence=data['recurrence'][0], 
                                    is_recurring = unlocked['is_recurring'],
                                    status ='pending', 
                                    routing = unlocked['routing'] if 'routing' in data else None,
                                    auto_deposit = unlocked['auto_deposit'] if 'auto_deposit' in unlocked else False,
                                    recurrence_interval = unlocked['recurrence_interval'] if 'recurrence_interval' in data else None,
                                    first_occurrence = unlocked['date']
                                    )
        
        new_income.normalize_income()
        self.data_stream.file_manager.add_income(new_income)    
        self.data_stream.finalize_update()



    def update_bills(self, new_key, data):

        today = date.today()
        self.generate_expense_id()
        self.validate_cash_flow(data)
        due = datetime.strptime(data['date'], "%m/%d/%Y").date()

        new_expense = Bill(identifier=self._new_expense_id,
                                    name=new_key, 
                                    payment=float(data['amount']),
                                    payment_method='',
                                    expense_type='fixed',
                                    due_date=due,
                                    is_recurring=True,
                                    status=data['status'],
                                    auto_pay=False,
                                    routing=data['routing'],
                                    recurrence='monthly',
                                    tag = '',


                                    recurrence_interval=data['recurrence_interval'],
                                    grouping='',
                                    initial_due_date=due
                                    )
        
        new_expense.normalize_expense()
        self.data_stream.file_manager.add_expenses(new_expense)


        


    
                # ((((((((((((((((((((   NEW TRANSACTION OPERATIONS   ))))))))))))))))))))





    def _prepare_transaction_data(self, data:dict):
        """
        Prepares and verifies data for transaction generation process
        Default data if not found is date.today()
        A failed transaction type will returns a in information request

        Parameters
        ---------
            data: dict
                dictionary of list values 
        

        """
        if not data['float_value']:
            return 

        self._generate_transaction_number()

        # verify access to data folders
        t_type = prep.validate_context(files = data, folder= 'transaction_type',  index = 0)
        t_date = prep.validate_context(files = data, folder  = 'date', index = 0)
        t_amount = prep.validate_context(files = data, folder = 'float_value', index = 0)

        if not t_amount:
            print("unable to process a transaction without a valid amount.")
            return
        if not t_date:
            transaction_date = date.today()
        else:
            transaction_date = t_date
        
        if not t_type:
            context = data['context']
            for value in context:
                if value in self.VALID_TRANSACTION_TYPES:
                    t_type = value
                    data['transaction_type'].append(value)
        
        if t_type and t_type not in self.VALID_TRANSACTION_TYPES:
            print("Failed to find transacton_type for processing. ")
            return
        if not t_type:
            print('no valid transaction could be processed....')
            return
    
        # verify data extracted from the the lists are date and float objects
        transaction_amount, notes = prep.float_context(t_amount)
        transaction_date, note = prep.date_context(t_date)
        if not transaction_date:
            transaction_date = date.today()
        
        self._generate_transaction(t_type, transaction_amount, transaction_date, data)


    def _generate_transaction(self, txn_type, txn_amount, txn_date, data: dict):
        """
        Summary
        -----------------
        Creates a new transaction object and double entry copy using preprocessed data. All semantic
        validation is assumed to be complete. Primary and Secondary }ccounts are identifies by 
        local method self.verify_accounts
        
        Secondary transactons are created with copy.deepcopy. This is phase 1 in the transacton
        generation operaton
        

        Parameters
        ---------
        txn_type: str
            transaction type 'deposit', 'withdrawal', 'purchase', 'payment', transfer.
        txn_amount: float
            prepared float value for amounts.
        txn_date: date
            prepared date object for transactino instance.
        data: dict
            same referenced data dictionary from prepare transaction data.


        See Also
        --------
            "verify_accounts"  
                Validates account names for double‑entry processing.

            "get_account_info"  
                Returns account codes and account numbers.
            
            "process_transaction" 
                Step 2 in transaction generation operations.

        Notes
        -----
        - Check 'self.verify_accounts' for key errors and missing dat.
        - Only 'transaction.transaction_classifer' is not set during generation.
        """
        primary, secondary, acc_data = self.verify_accounts(data)

        if primary == 'pending':
            return
        
        primary_code, primary_acc_num = self.get_account_info(primary, by_name=True)

        secondary_code, secondary_acc_num = self.get_account_info(secondary, by_name = True)
        primary_transaction = Transaction(transaction_number=self._next_transaction_number, 
                                            transaction_type = txn_type, 
                                            transaction_date=txn_date,
                                            transaction_amount=  txn_amount,
                                            description = acc_data['description'][0] if data['description'] else '')
        secondary_transaction = copy.deepcopy(primary_transaction)
        primary_transaction.account_code = primary_code
        secondary_transaction.account_code = secondary_code


        primary_transaction.is_primary = 1
        secondary_transaction.is_primary = 0
   
        self.process_transaction(primary_transaction, secondary_transaction, primary_acc_num, secondary_acc_num, acc_data)

    
        

    def process_transaction(self, primary_transaction, secondary_transaction, primary_account, secondary_account, data):
        """
        New Transaction Generation Step 2

        Summary
        ------
        Processes 'transaction_classifier' for both promary and secondary transactino objects. The
        appropriate accounts are then debited and credited for double entry. All transactions are
        updated and saved to the ledger prior to reprprocessing if it's a depost
        
        For deposit transactions, an 'income' transaction will re-create a second set of transactons 
        for cash recieved and income account balances. 

        Parameters
        ---------
        primary_transaction: class instance
            asset transactino typically, effecting the priamry account.
        secondary_transaction: class instance
            double entry transaction copy.
        primary_account: str
            primary account name.
        secondary_account: str
            secondary account name.
        data: dict
            original data dictionary.


        See Also
        -------
            "process_transaction_type"  
                determines transaction_classification for primary and secondary.
            "debit_account_balance"
                debits approriate balances + or - amount.
            "credit_account_balance"
                credits approriate balances + or - amount.
            "process_income"
                generates 2 extra transactions if deposit is an income type.

        Notes
        -----
        - Income generates a 2nd transaction process automatically. The deposit will
            subtract from cash.  A secon cash received transactio is created automatically. 
        - Each Primary and secondary transactio is paired by the same transactino number.
        """

        
        amount = primary_transaction.transaction_amount

        self.process_transaction_type(primary_transaction, secondary_transaction)
        if primary_transaction.transaction_classifier == 'debit':
            self.debit_account_balance(primary_transaction.account_code, amount)
            self.credit_account_balance(secondary_transaction.account_code, amount)
        else:
            self.credit_account_balance(primary_account, amount)
            self.debit_account_balance(secondary_account, amount)

        self.ledger.add_primary_transaction(primary_transaction)
        self.ledger.add_double_entry_transaction(secondary_transaction)
        self.ledger.save_transaction_ledger()

        # process deposit type after saving to the database. 
        if primary_transaction.transaction_type == 'deposit':
            for word in data['account_name']:

                if self.balance_sheet.is_income_account(account_name=word):
                    self.process_income(primary_transaction, word)
                    break

        response = f"A {primary_transaction.transaction_type} transaction has been recored in thhe amount of {primary_transaction.transaction_amount}."
        self.data_stream.finalize_update(notification = response)

    


    def process_transaction_type(self, primary_transaction, double_entry_transaction):
        """
        Step 3 in transaction generation operations

        Summary
        ------
        Transaction type determines transactions classification 'debit' or 'credit'. If the primary
        tranasaction is set to credit, the secondary will be debit, and vice versa. 

        Attributes
        ---------
        primary_transaction: class instance 
            The primary transactino typically crediting an asset account or debiting for deposits
        secondary_transaction:  class instance
            double entry copy

        Yields
        -----
            transaction.transaction_classifier : str
                'debit' or 'credit' classifications
        """
    
        if primary_transaction.transaction_type.lower() == 'deposit'  or primary_transaction.transaction_type.lower() == 'income':
            primary_transaction.transaction_classifier = 'debit'
            double_entry_transaction.transaction_classifier = 'credit'

        else:
            primary_transaction.transaction_classifier = 'credit'
            double_entry_transaction.transaction_classifier = 'debit'




    def process_income(self, primary, classification):
        """
        Final income received generator

        Summary
        -------
        Creates two trnasactions, one for debiting cash accounts for income, and one
        that credits the income account. Income accounts include 'salary', 'tax returns', 
        and other forms of recieved income.

        The transaction pair is created based on the income classificaion an primary transaction
        data.  

        Parameters
        --------
        primary: class object
            the primary transaction object  
        
        classification: str
            the income account

        Notes
        -----
        - This function completes the entire transaction generation operation a 2nd timee.
        - Only income types are reprocessed. Cash deposits do 'not' debit cash accounts. 
        """
        date_str = datetime.strftime(primary.transaction_date, "%m/%d/%Y") # gets string date for reprocessing
        
        income_data = {'date': [date_str], 'float_value': [str(primary.transaction_amount)],
                                  'account_name': ['cash', classification],
                                  'transaction_type': ['income'],
                                  'description': ['income received'], 'account_type': ['income'],
                                  'secondary_account': [classification] }
        
        self._prepare_transaction_data( data=income_data)

    # def generate_response(self, message:str, data:dict, context:dict):




    def verify_accounts(self, data):
        primary = None
        secondary = None
        print(f"Source:  {self}    method:  verify_accounts")
        print("checking data.......")
        print(data)
        account_data = data
        for word in data['account_name']:
            if self.balance_sheet.is_asset_account(account=word) and primary is None: 
                primary = word 
            if self.balance_sheet.is_expense_account(account_name = word) and secondary is None: 
                secondary = word 
            elif self.balance_sheet.is_income_account(account_name = word) and secondary is None:
                secondary = word
            elif self.balance_sheet.is_liability_account(account_name = word) and secondary is None:
                secondary = word
            elif self.balance_sheet.is_equity_account(account_name=word) and secondary is None:
                secondary = word
        
        print("resetting primary and secondary accounts")
        print(f" primary {primary}  secondary  {secondary}")
        if 'deposit' in data['transaction_type'] or 'withdrawal' in data['transaction_type']:
                secondary = 'cash'
        
        if 'deposit' in data['transaction_type']:
            print()
            print(f"Source:   {self}   method:   verify_accounts")
            print("The transactino type is a deposit")
            if len(data['account_name']) < 2:
                print(f" The length of te accounts data is {repr(len(data['account_name']))}")
                print("preparing cache..............")
                # cache = {"data": data, 'slot': self._prepare_transaction_data}
                print("transmitting message.............to datastream.request_information")
                self.accounting_coordinator.configure(pending_action = self._prepare_transaction_data, 
                                                      reference_files = data, file_name= 'account_name', 
                                                      message_log ={'confirmation': 'confirm_income_deposit'} )
                message = accounting_responses.get_message_context(request = {'confirmation': 'confirm_income_deposit'})

                
                # request = SystemResponse('accounting', response = message, preferred = True, follow_up = True)
                
                self.data_stream.system_information_request("accounting", message, follow_up = True)
                return 'pending', None, None
                    # account_data['account_name'].append('cash deposit')

        if 'transfer' in  data['transaction_type']: 
            primary = prep.account_context(files= data, folder = 'account_name', index = 0)
            secondary= prep.account_context(files= data, folder ='account_name', index = 1)
            # primary = data['account_name'][0]
        
        if secondary  in  ['checking', 'savings', 'business'] and primary =='cash':
            if 'cash_received' not in data['transaction_type']:
                secondary = primary
                primary = secondary

        # if 'purchase' in data['transaction_type']:
        #     if len(data['account_name']) < 2:


        if primary is None: 
            primary = self.primary_account
        if secondary is None:
            cache = {"data": data, 'slot': self._prepare_transaction_data}
            message = accounting_responses.get_message_context(request = {'information_request': 'request_secondary_account_name'})
            self.accounting_coordinator.configure(pending_action = self._prepare_transaction_data, 
                                                      reference_files = data, file_name= 'account_name')
            self.data_stream.system_information_request("accounting", message, follow_up = True )
            return 'pending', None, None
        print(f"returning accounts primary:  {primary}  secondaary: {secondary}")

        return primary, secondary, account_data
    
    
    def get_financial_health(self):
        expense_amounts = self.ledger.get_all_expenses()
        total = sum(expense_amounts)
    

    def finalize_job(self, data:dict):
        print("Finallizing job............")
        
        # pending_operation = package[0]
        # context = package[1]
        user_response = data
        pending_data = self.accounting_coordinator.reference_files
        print(f"Reference files:  {pending_data}")
        # # print("pending operation...")
        # # print(user_response)
        print("User data", user_response)
        # data = self.accounting_coordinator.reference_flles
        folder = self.accounting_coordinator.file_name
        value = prep.account_context(files = user_response, folder = folder)
        if value:
            if value not in pending_data[folder]:
                pending_data[folder].append(value)
        print(f"The found value is: {value}")
        print("Printing th oringal data after update:")
        print(pending_data)
    
        self.accounting_coordinator.pending_action(pending_data)
        
    
    def get_follow_up(self, context : bool):
        print(f"Source:  {self}    method:  get_follow_up")
        print(f"received confirmation as {context}")
        context = self.accounting_coordinator.message_log
        print("the context message request stored in the coordinator:")
        print(context)
        message = accounting_responses.get_confirmation_message(context, 'accounting')
        if message:
            # follow_up = SystemResponse('accounting', response = message,
            #                              preferred = True, follow_up = True)
            self.data_stream.system_information_request("accounting",  message, follow_up = True)
            
    # def confirm_question(self, confirmed: bool):
    #     if confirmed:
    #         if self.department_request:
    #             confirm_process = confirmations['accounting']['confirm_income']['actions']['confirm']
    #             key = confirmations['accounting']['confirm_income']['key']
    #             action_message = random.choice(missing_data[key])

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
        print(cls._next_transaction_number)
    
    
    def __init__(self, transaction_number = 0, 
                 transaction_type = '', 
                 transaction_date = date, 
                 transaction_amount = 0., 
                 transaction_classifier = '',
                 description  = '', 
                 account_code = ''):

        self.transaction_number = transaction_number
        self.transaction_type = transaction_type
        self.transaction_date = transaction_date
        self.transaction_amount = transaction_amount
        self.transaction_classifier = transaction_classifier
        self.description = description
        self. account_code = account_code
        self.index = 0


    
    def __str__(self):
        transaction_string = f"Transaction Number: {self.transaction_number}, Type: {self.transaction_type}, Date: {self.transaction_date}, Amount: {self.transaction_amount}, Classifier: {self.transaction_classifier}, Description: {self.description}, Account Code: {self.account_code}"
        return transaction_string
    

    def _generate_transaction_number(cls, db_path = r'C:\Users\zdrec\projects\FinanceApp\data\financial_data.db'):
        """
        Retreive the last transaction id number from the databas and 
        return the next value. 

        Returns
        ------
        next_transaction_number : int
            The next available transaction number (last recorded number + 1) 
        """
        conn = sqlite3.connect(db_path)
        c = conn.cursor()
        try:
            c.execute("SELECT MAX(transaction_number) FROM transactions")
            result = c.fetchone()
            last_number = result[0] if result and result[0] is not None else 0
        except Exception as e:
            print(f"Failed to fetch transaction number: {e}")
            last_number = 0
            #last_number = result[0] if result[0] is not None else 0
            
        _next_transaction_number = last_number + 1
        return _next_transaction_number
    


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


############# getting the class methods
       
# Transactions.get_ntn()

# txn = Transactions()
# txn.__class__.get_ntn()  # Accesses the class of the instance
# def get_ntn(self):
#     print(self.__class__.next_transaction_number)

class Accounts:
    def __init__(self,account_number = 0, 
                 account_name = '', 
                 account_code = '', 
                 account_type = '', 
                 account_balance = 0.,
                 display_name = '',
                 classification = ''):
        
        self.account_number = account_number
        self.account_name = account_name
        self.account_code = account_code
        self.account_type = account_type
        self.account_balance = account_balance
        self.display_name = display_name
        self.classificaton = classification
        # accounts_list = []
        # account_transactions:Dict[str, List[Transactions]] = field(default_factory=dict)

    def __str__(self):
        account_string = f"account_number: {self.account_number}, account_name: {self.account_name}, account_code: {self.account_code}, type: {self.account_type}, balance: {self.account_balance}, display: {self.display_name}, classification: {self.classificaton}"
        return account_string
    def __repr__(self):
        return self.__str__() 
    




class Ledger:
    def __init__(self, connection):
        self.conn = connection
        self.limit = 25
        self.offset = 0

        self.transaction_ledger = []
        self.debit_ledger = []
        self.credit_ledger = []
        self.transaction_cache = []
        self.account_transactions = Dict[str, List[Transaction]]
    
    # def get_trasactions(self):
    #     statements.load_transactions(self.limit, self.offset)

    # def add_transactions(self, transaction):
    #     self.transaction_ledger.append(transaction)


@dataclass
class Liabilities(Accounts):
    credit_cards:float = 0.0
    accounts_payable:float = 0.0
    short_term_loans:float = 0.0
    long_term_loans:float = 0.0
    unearned_fees:float = 0.0
    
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
        return f"{self.credit_cards}, {self.accounts_payable}, {self.short_term_loans}, {self.long_term_loans}, {self.unearned_fees}"
    
    def __iter__(self):
        return super().__iter__()

    def __post_init__(self):
        super().__init__()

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
    tax_returns:float = 0.0
    interest:float = 0.0
    sales_revenue = 0.0
    commissions_and_bonuses = 0.0
    rent_income:float = 0.0
    capital_gains:float = 0.0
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




@dataclass
class BalanceSheet:
    assets: Assets = field(default_factory=Assets)
    stockholders_equity: Equity = field(default_factory=Equity)
    liabilities: Liabilities = field(default_factory=Liabilities)

    def is_asset_account(self, account):
        assets = Assets()
        return hasattr(assets, account)

    def is_liability_account(self, account_name):
        liabilities = Liabilities()
        return hasattr(liabilities, account_name)

    def is_equity_account(self, account_name):
        equity = Equity()
        return hasattr(equity, account_name)
    
    def is_expense_account(self, account_name):
        expense = Expenses()
        return hasattr(expense, account_name)

    def is_income_account(self, account_name):
        income = Income()
        return hasattr(income, account_name)  

    def update_balance_sheet(assets, equity, liabilities): 
        balance_sheet = BalanceSheet(assets, equity, liabilities)
        return balance_sheet

# @ dataclass
# class StatementOfStockholdersEquity(Equity):
#     #details: Dict[str, Dict[str, float]] = field(default_factory=dict)
#     equity:Equity = field(default_factory = Equity)

    
# @ dataclass
# class TrialBalance():
#     trial_balance:List[Transactions]
#     def total_debit(self):
#         return sum(t.debit for t in self.transactions)
#     def total_credit(self):
#         return sum(t.credit for t in self.transactions)

# @ dataclass
# class IncomeStatement():
#     #implement logic
#     revenue:Income = field(default_factory = Income)
#     expenses:Expenses = field(default_factory = Expenses)

#     def get_total_revenue(self):
#         total_revenue = sum(getattr(self.revenue, attr) for attr in vars(self.revenue))
#         return total_revenue

#     def get_total_expenses(self):
#         total_expenses = sum(getattr(self.expenses, attr) for attr in vars(self.expenses))
#         return total_expenses

#     def get_net_income(self):
#         total_revenue = self.get_total_revenue()
#         total_expenses = self.get_total_expenses()
#         net_income = total_revenue - total_expenses
#         return net_income






@dataclass
class Bill:
    identifier: int
    name: str
    payment_method: str 
    payment: float
    due_date: date | None = None
    expense_type: str = '' 
    is_recurring: bool = True
    status: str = ''
    routing: str = None
    auto_pay: bool = False
    recurrence: str = None  # "monthly", "weekly", etc.
    tag: str = None
    recurrence_interval: int = 0
    grouping: str = None
    initial_due_date: date | None = None

    # def __post_init__(self):
    #     self.set_due_dates()


    def _get_log_(self):
        return { 

                'identifier': self.identifier, 'name': self.name,
                'payment_method': self.payment_method, 'payment': self.payment,
                'tag': self.tag, 'expense_type': self.expense_type,
                'is_recurring': self.is_recurring, 'status':self.status, 
                'routing': self.routing, 'auto_pay': self.auto_pay, 
                'recurrence': self.recurrence, 'recurrence_interval': self.recurrence_interval

                }
        

    def normalize_expense(self):
            if self.is_recurring:
                self.is_recurring = 1
            else:
                self.recurring = 0
            if self.auto_pay:
                self.auto_pay = 1
            else:
                self.auto_pay = 1
            if not self.routing:
                self.routing = ''
            if not self.recurrence:
                self.recurrence = ''
            if not self.tag:
                self.tag = ''

    def set_due_dates(self):
        today = date.today()
        today = date.today()
        
        
        recurrence = (self.recurrence or "").lower()
        if recurrence == 'weekly':
            while self.due_date < today: 
                self.due_date += timedelta(days=7)
        elif self.recurrence.lower() == 'bi-weekly':
                while self.due_date < today:
                    self.due_date += timedelta(weeks=2)
        elif self.recurrence.lower() == 'bi-monthly':
            while self.due_date < today:
                month = self.due_date.month + 1 if self.due_date.month < 12 else 1
                year = self.due_date.year if month > 1 else self.due_date.year + 1
                day = 15 if self.due_date.day <= 15 else 1
                self.due_date = date(year, month, day)
        elif recurrence == 'monthly':
            while self.due_date < today:
                # advance month
                month = self.due_date.month + 1 if self.due_date.month < 12 else 1
                year = self.due_date.year if month > 1 else self.due_date.year + 1

                # structural day (original due date)
                target_day = self.initial_due_date.day if self.initial_due_date else self.due_date.day

                # clamp to last valid day of the month
                last_day = monthrange(year, month)[1]
                day = min(target_day, last_day)

                self.due_date = date(year, month, day)



@dataclass
class IncomeSource:
    income_id: int
    source: str
    classification: str
    net_amount: float
    gross_amount: float
    tax_amount: float 
    recurrence: str
    payment_method: str 
    status: str = 'pending'
    is_recurring: bool = True
    next_occurrence: date | None = None
    routing: str | None = None
    auto_deposit: bool = False
    recurrence_interval: int = 0
    first_occurrence: date | None = None
    


    occurrences : dict = field(default_factory=dict)
    

    def _get_log_(self):
        return { 

                'income_id': self.income_id, 'source': self.source,
                'payment_method': self.payment_method, 'net_amount': self.net_amount,
                'gross_amount': self.gross_amount, 'tax_amount': self.tax_amount,
                'next_occurrence': self.next_occurrence, 'classification': self.classification,
                'is_recurring': self.is_recurring, 'status':self.status, 
                'routing': self.routing, 'auto_deposit': self.auto_deposit, 
                'recurrence': self.recurrence, 'recurrence_interval': self.recurrence_interval


        }
    
    def normalize_income(self):
            if self.is_recurring:
                self.is_recurring = 1
            else:
                self.is_recurring = 0
            if self.auto_deposit:
                self.auto_deposit = 1
            else:
                self.auto_deposit = 0
            if not self.routing:
                self.routing = ''
            if not self.recurrence:
                self.recurrence = ''


    def project_incomes(self):
        from calendar import monthrange
        today = date.today()
        recurrence = (self.recurrence or "").lower()

        if recurrence == 'monthly':
            # Determine next month/year
            if today.month < 12:
                month = today.month + 1
                year = today.year
            else:
                month = 1
                year = today.year + 1

            anchor_day = int(self.first_occurrence.day) if self.first_occurrence else today.day

            day = min(anchor_day, last_day)
            self.occurrences[f"{self.next_occurrence.strftime('%B')}"] = self.next_occurrence
        elif recurrence == 'weekly':
            year = today.year
            month = today.month 
            last_day = monthrange(year, month)[1]
            i = self.first_occurrence.day
            index = 1
            while i <= last_day:
                self.occurrences[f"income {str(index)}"] = date(year, month, i)
                i += 7
                index += 1
                 

    def calculate_next_occurrence(self):
        from calendar import monthrange
        from datetime import timedelta, date
        today = date.today()
        
        
        recurrence = (self.recurrence or "").lower()
        if recurrence == 'weekly':
            while self.next_occurrence < today: 
                self.next_occurrence += timedelta(days=7)
            print()
            print("checking for the first monthly occurrence......")
            first = self.next_occurrence 
            print(f"the first occurrence is: {first}")

            while True: 
                prev = first - timedelta(days=7) 
                print(f"checking previous occurrence: {prev} against the current first occurrence: {first}")
                print()
                if prev.month != first.month: 
                    break 
                first = prev 
            print(f"the first occurrence is: {first}")
            self.first_occurrence = first

        elif recurrence == 'bi-weekly':
            while self.next_occurrence < today:
                    self.next_occurrence += timedelta(days=14)
            first = self.next_occurrence 
            while True: 
                prev = first - timedelta(days=14) 
                if prev.month != first.month: 
                    break 
                first = prev 
            self.first_occurrence = first
                
        elif recurrence == 'bi-monthly':
            today  = date.today()
            if today.day <= 15:
                self.next_occurrence = date(today.year, today.month, 15)
            else:
                mon = today.month + 1 if today.month < 12 else 1
                year = today.year if today.month < 12 else today.year + 1
                self.next_occurrence = date(year, mon, 1)
            self.first_occurrence = date(today.year, today.month, 1) 



    def generate_income_occurrences(self):
            print(f"Source:  {self}:  process:  generate_income_occurrences")
            print("Starting income generation")
            print("generating incomes for the ledger......")
            self.calculate_next_occurrence()
            self.project_incomes()
            print(" the final next occurrence is:  ", self.next_occurrence)
            print("the first occurrence is: ", self.first_occurrence)

   

