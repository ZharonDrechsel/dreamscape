#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt

from datetime import timedelta, date
from calendar import monthrange
from dataclasses import dataclass, field
# import computations as comp
from typing import Dict, List 
import copy
# from ..accounting import computations as comp
from datetime import date, datetime, timedelta
import sqlite3
from datetime import datetime,  date
from .. import semantics as prep
from ..logistics import Logistics
import random
from . import accounting_responses
from ..gui.ritualUI.coordinator import Coordinator
from . import income_source_operations as op
# from app.accounting.ledger import Ledger
import logging

logging.basicConfig(
    filename='dreamscape_accounting.log',
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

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
        # self.ledger = Ledger()

    
        self.data_stream.request.connect(self.process_requesst)
        self.data_stream.follow_up.connect(self.get_follow_up)
        self.data_stream.update_follow_up.connect(self.follow_up)
        self.data_stream.accounting_follow_up.connect(self.finalize_job)
        self.data_stream.primary_account.connect(self._set_primary_account)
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
        Receives data from request signal and applies related functions for processing

        Parameters
        ---------
        request_form: dict
          
            data dictionary from entry form or commmand control.

        """

        print()
        print(f"SOURCE -- {__name__}  method -- prepare_transaction_data")

        try:
            request = next(iter(request_form))
        except Exception:
            print("An error occurrd getting the reqeust...")
            logging.debug(f"SOURCE -- {__name__} can't access request method -- process_request")
            self.data_stream.relay_system_message("Sorry I lost the track of the request, try again please.")
            self.data_stream.restore_environment()
            return
        
        data = request_form[request]
        print("found routing")
        print(request)
        print("found data")
        print(data)
         
        if not request or not data:
            logging.debug(f"SOURCE -- {__name__}  method -- process_request")
            self.data_stream.restore_environment()
            return

        if request == 'create_expenses':            
            self.update_bills(data)
            return

        if request == 'create_transactions':
            self._prepare_transaction_data(data)
            return

        if request == 'create_income':
            self.generate_income(data)
            return
        
        if request in ['revise_accounts']:
            self.update_account(data)
            return

        self.data_stream.display_message("Sorry I couldn't process that request.")
        self.data_stream.restore_environment()
        return


    def _access_files(self, folder):
        file = getattr(self.ledger.file_cabinet, folder) if self.data_stream else None
        return file

    def _set_primary_account(self, account:str):
        if account:
            self.primary_account = account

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
            logging.info("something happened")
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
                        
        self.data_stream.display_message(message="The account was not found\nPlease check the account name and try again") 
        self.data_stream.resore_environment()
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
        self.data_stream.display_message(message="The account was not found\nPlease check the account name and try again") 
        self.data_stream.resore_environment()        
        return
    
    
    def update_account(self, info: dict):
        """
        Updates account balances only. Can handle one or multiple accounts

        Parameters
        ---------
            info: dict
                data dictionary containing lists of values

        """
        missing = []

        if not info['account_name'] or not info['float_value']:
            if not info['account_name']:
                missing.append("account name")
            if not info['float_value']:
                missing.append("float value")
            
            self.accounting_coordinator.configure(pending_action = self.update_account, job = "request",
                                                    reference_files = info, file_name= missing[0] if len(missing) == 1 else missing, 
                                                    message_log ={'confirmation': 'confirm_income_deposit'}) 
            message = accounting_responses.get_message_context(request = f"I'm mising the {'and '.join(missing)} to update the account balance. Can you provide that?")                            
            self.data_stream.system_information_request("accounting", message, follow_up = True)
            
            print(f"Missing information for updating accounts: {missing}")
            return
        
        # matches names and amounts (assumes key: value pais)
        pairs = list(zip(info['account_name'], info['float_value']))
        name = None
        amount = None
        
        for i, (key, value) in enumerate(pairs):
            for account in self.ledger.file_cabinet.accounts_folder['accounts']:
                if account.account_name == key:
                    name = key
                    check = prep.float_context(value)
                    if check:
                        amount = value
                    else:
                        print(f"Invalid float value for account balance: {value}")
                        self.data_stream.display_message("Sorry, I couldn't process that amount. Please provide a valid number.")
                        self.data_stream.restore_environment()
                        return
                    account.account_balance = float(amount) 
        
        if name and amount:
            message =f"Your {name} account has been changed to ${amount}"
        else:
            message = "An account has been updated"

        self.ledger._save_accounts_ledger()
        # self.data_stream.update_data()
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
        missing = {}


        for k, v in data.items():
            value = prep.validate_context(data, folder = k, index = 0)
            unlocked[k] = value
            

        if 'recurrance' in unlocked:
            if unlocked['reccurrence'].lower() not in self.RECURRENCE_INTERVALS:
                context = data['dependencies']
                for x, y in context.items():
                    if str(x) in self.RECURRENCE_INTERVALS:
                        unlocked['recurrence'] = str(x)

        if 'is_recurring' in unlocked and unlocked['is_recurring'].lower() in ["yes", "true", "correct", "yep", "recurring", "recurrance"]:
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
        required_fleds = ["first_occurrence", "next_occurrence", "creation_date", "source",
                          "classification", "account_type", "gross_amount", "net_amount",
                          "recurrence"]
        unlocked = {}
        for k, v in data.items():
            value = prep.unlock_files(data, folder = k, index = 0)
            unlocked[k] = value
            
        print()
        print(f"SOURCE:  {__name__}  method:  generate_income")
        
        self.generate_income_id()

        today = date.today()
        missing = {}
        
        unlocked, data = op.validate_recurrence(unlocked, data)
        unlocked, data = op.validate_salary(unlocked, data, cash_flow = 'income')
        unlocked, data = op.get_occurences(unlocked, data, cash_flow='income')
        unlocked, data = op.validate_income(unlocked, data)
        unlocked, data = op.validate_source(unlocked, data)
        
        date_check = unlocked.get('date', None)
        if not date_check:
            unlocked['date'] = today
        if isinstance(date_check, str):
            date_set = datetime.strptime(date_check, '%m/%d/%Y').date()
            unlocked["date"] = date_set


        print(f"{unlocked["date"] if 'date' in unlocked else 'No Date Found'}")
        print(f"date type -- {type(unlocked['date'] if 'date' in unlocked else 'still no date found')}")
        routing = unlocked.get("routing", None)
        if not routing:
            unlocked["routing"] = self.primary_account

        unlocked["status"] = "pending" 
        unlocked["direct_deposit"] = True     
        print(f"income id {self._new_income_id}")
    

        for value in required_fleds:
            if value not in unlocked or not unlocked[value]:
                missing[value] = []
        
        if missing:
            values = ', '.join(missing)
            self.accounting_coordinator.configure(job = "request", 
                                                pending_action = self.generate_income, 
                                                    reference_files = data, 
                                                    file_name= [key for key in missing.keys()])
            message = random.choice(accounting_responses.REQUEST["request_cashflow_information"])
            final_request = f"{message}\n\n{values}"
            self.data_stream.system_information_request("accounting", final_request, follow_up = True)
            return 
        # unlocked = self.validate_cash_flow(data, source = 'income')
        

        new_income = IncomeSource(income_id=self._new_income_id,
                                    source = unlocked["source"] if 'source' in unlocked else '',
                                    tag = unlocked['tag'] if 'tag' in unlocked else '', 
                                    classification = unlocked['classification'] if 'account_type' in unlocked else '',
                                    net_amount = unlocked['net_amount'],
                                    gross_amount = unlocked["gross_amount"],
                                    tax_amount = unlocked['gross_amount'] - unlocked["net_amount"],
                                    recurrence=unlocked['recurrence'],
                                    payment_method = unlocked['payment_method'] if 'payment_method' in unlocked else '',
                                    routing = unlocked['routing'] if 'routing' in data else '',
                                    status ='pending', 
                                    first_occurrence = unlocked['date'],
                                    next_occurrence = unlocked["date"],
                                    source_creation = unlocked['date'], 
                                    is_recurring = unlocked['is_recurring'] if 'is_recurring' in unlocked else True,
                                    auto_deposit = unlocked['auto_deposit'] if 'auto_deposit' in unlocked else False,
                                    recurrence_interval = unlocked['recurrence_interval'] if 'recurrence_interval' in data else 1,
                                    )
        
        new_income.normalize_income()
        message = f"A new income source has been added to your ledger for {unlocked['source']}. View the ledger for more infomraton."
        
        self.data_stream.create_ledger_item.add("accounting", "income", new_income)    
        self.data_stream.finalize_update(notification = message)


        inform = "Heres the details. If you need to make adjustments you can edit it in the forms.\n\n"
        structure = f"{unlocked["classification"]} Income:  {unlocked['source']}\n---------------------------------------------"
        data_message = f"Projected Gross -- {unlocked['gross_amount']}\n" \
        f"Projected Net -- {unlocked['net_amount']}\nTaxes Deducted -- {unlocked['tax_amount']}\n"\
        f"Recurring {unlocked['recurrence']}"
        final_message = inform + structure + data_message
        self.data_stream.display_message(final_message)

    def update_bills(self, data):
        
        required_fields = {"payment" : "Payment Amount",
                           "due_date" : "Due Date",
                           "recurrence" : "Frequency of Payments",
                           "name" : "Bill Name"}
        
        today = date.today()
        unlocked = {}
        missing = {}
        field_log = []

        self.generate_expense_id()
        for k, v in data.items():
            value = prep.unlock_files(data, folder = k, index = 0)
            unlocked[k] = value

        print(data)
        print(unlocked)
        print(f"Date:  {unlocked["date"]}")
        print(f"type:  {type(unlocked["date"])}")

        unlocked, data = op.validate_recurrence(unlocked, data)
        unlocked, data = op.validate_salary(unlocked, data, cash_flow = 'bills')
        unlocked, data = op.get_occurences(unlocked, data, cash_flow='bills')
        print("finnalizing date check ------")
        print(unlocked)

        account =  unlocked.get("account_name", None)
        if account and self.balance_sheet.is_expense_account(account.strip()):
            unlocked['name'] = account
        
        if 'name' not in unlocked  or not unlocked['name']:
            for word in [str(t) for t in data['dependencies'].keys()]:
                if self.balance_sheet.is_expense_account(word.strip()):
                    unlocked['name'] = word
                    break
        
        if 'name' not in unlocked or not unlocked['name']:
            unlocked, data = op.extract_name(unlocked, data)
        
        unlocked['payment_method'] = 'direct_deposit'
        unlocked['tag'] = 'bill'

        for field, header in required_fields.items():
            if field not in unlocked or not unlocked[field]:
                missing[header] = []
                field_log.append(field)

        if missing:
            values = "\n".join(missing)
            self.accounting_coordinator.configure(job = "request", 
                                                pending_action = self.update_bills, 
                                                    reference_files = data, 
                                                    file_name= field_log)
            message = random.choice(accounting_responses.REQUEST["request_cashflow_information"])
            final_request = f"{message}\n\n{values}"
            self.data_stream.system_information_request("accounting", final_request, follow_up = True)
            return 

        new_expense = Bill(identifier=self._new_expense_id,
                                    name=unlocked['name'] if 'name' in unlocked else '', 
                                    payment=unlocked['payment'] if 'payment' in unlocked else unlocked['float_value'],
                                    payment_method='',
                                    expense_type='fixed',
                                    due_date=unlocked['due_date'] if 'due_date' in unlocked else unlocked['date'],
                                    tag = unlocked['tag'],
                                    is_recurring=True,
                                    status=unlocked['status']  if 'status' in unlocked else "upcoming",
                                    auto_pay=False,
                                    routing=unlocked['routing'] if 'routing' in unlocked else self.primary_account,
                                    recurrence=unlocked["recurrence"] if "recurrence" in unlocked else "monthly",
                                    recurrence_interval=int(unlocked['recurrence_interval']) if "recurrence_interval" in unlocked else 1,
                                    initial_due_date=unlocked['due_date'],
                                    grouping='direct'
                                    
                                    )
        message = f"A new expense source has been created and added to the ledger {unlocked['name']}. View the ledger for more infomraton."
        new_expense.normalize_expense()
        self.data_stream.create_ledger_item("accounting", "expenses", new_expense)
        self.data_stream.finalize_update(notification = message)

        inform = "Heres the details. If you need to make adjustments you can edit it in the forms.\n\n"
        structure = f"{unlocked["expense_type"]} Expense:  {unlocked['name']}\n---------------------------------------------"
        data_message = f"Payment -- {unlocked['payment']}\n" \
        f"Due Date -- {unlocked['due_date']}\nStatus -- {unlocked['status']}\n"\
        f"Recurring {unlocked['recurrence']}"
        final_message = inform + structure + data_message
        self.data_stream.display_message(final_message)

        


    
                # ((((((((((((((((((((   NEW TRANSACTION OPERATIONS   ))))))))))))))))))))





    def _prepare_transaction_data(self, data:dict, _tcu = 0):
        """
        Prepares and verifies data for transaction generation process
        Default data if not found is date.today()
        A failed transaction type will returns a in information request

        Parameters
        ---------
            data: dict
                dictionary of list values 
        

        """

        
        if 'float_value' not in data or not data['float_value']:
            print("transmitting message.............to datastream.request_information")
            self.accounting_coordinator.configure(job = "request", 
                                                  pending_action = self._prepare_transaction_data, 
                                                      reference_files = data, 
                                                      file_name= 'float_value')
            message = random.choice(accounting_responses.REQUEST["request_amount"])
            self.data_stream.system_information_request("accounting", message, follow_up = True)
            return 

        if 'transaction_type' not in data:
            data["transaction_type"] = []
        

        if 'account_name' not in data:
            data["account_name"] = []

        t_type = prep.unlock_files(files = data, folder= 'transaction_type',  index = 0)
        t_date = prep.unlock_files(files = data, folder  = 'date', index = 0)
        t_amount = prep.unlock_files(files = data, folder = 'float_value', index = 0)
        transaction_amount, notes = prep.float_context(t_amount) if t_amount else (None, None)
        if not transaction_amount:
            print("transmitting message.............to datastream.request_information")
            self.accounting_coordinator.configure(job = "request", 
                                                  pending_action = self._prepare_transaction_data, 
                                                      reference_files = data, 
                                                      file_name= 'transaction_type')
            message = random.choice(accounting_responses.REQUEST["request_transaction_type"])
            self.data_stream.system_information_request("accounting", message, follow_up = True)
            return 

        if not t_date:
            transaction_date = date.today()
        else:
            transaction_date = t_date
        

        if 'description' not in data or not data['description']:
            data['description'] = []
            print()
            print(F"SOURCE -- {__name__} method -- prepare_transaction data ")
            print(f"checking for descrpion -- tcu: {_tcu}")
            if t_type and t_type == "transfer":
                data['description'].append("balance transfer")
                pass
            if t_type and t_type == "deposit":
                if 'account_type' in data and any(w in ['income', 'salary', 'tax', 'tax_income', 'taxes'] for w in data["account_type"]):
                    source = data['source'] if 'source' in data else ''
                    data['description'].append(f"{source} salary income")
            # if  _tcu < 3 and not data['description']:
            #     parts = []      
            #     for k, v in data['dependencies'].items():
            #         if str(v) in ('compound','dobj'):
            #             print(f"found word {str(k)} with dependency {str(v)}")
            #             if str(k) not in self.VALID_TRANSACTION_TYPES and (str(k) not in ['transactions', 'transaction', 'transation', 'transactoin', 'trassacdtion'] or 'tran' not in str(k).lower()) and str(k) not in ['grocery', 'groceries', 'entertainment', 'misc', 'miscellaneous', 'hygiene', 'trnasportaion', 'gas', 'food']:
            #                 parts.append(str(k))
            #         if str(v) == 'pobj' and (not isinstance(k, float) and not isinstance(k, date)) and not str(k).isnumeric():
            #             parts.append(str(k))
            
            #     des = " ".join(parts)
                

            if not data['description']:

                ignore_words = set(self.VALID_TRANSACTION_TYPES + [
                    'transaction','transactions','transactoin','transation','trassacdtion',
                    'grocery','groceries','entertainment','misc','miscellaneous','hygiene',
                    'transportation','gas','food','for'
                ])

                parts = []

                for k, v in data['dependencies'].items():
                    token = str(k).lower()

                    # skip junk
                    if token in ignore_words:
                        continue
                    if token.isnumeric():
                        continue
                    if isinstance(k, float) or isinstance(k, date):
                        continue

                    # keep only meaningful nouns
                    if v in ('compound','dobj','pobj'):
                        parts.append(token)

                # remove duplicates while preserving order
                seen = set()
                clean_parts = []
                for p in parts:
                    if p not in seen:
                        clean_parts.append(p)
                        seen.add(p)

                des = " ".join(clean_parts)
            # Remove numbers and floats
            clean_parts = [
                p for p in clean_parts
                if not p.replace('.', '', 1).isdigit()
            ]

            # Remove articles
            clean_parts = [
                p for p in clean_parts
                if p not in ('a', 'an', 'the')
            ]

            # Join
            des = " ".join(clean_parts)
            data['description'].append(des)



            #     elif _tcu  and _tcu < 3:
            #         print("transmitting message.............to datastream.request_information")
            #         self.accounting_coordinator.configure(job = 'update', 
            #                                             pending_action = self._prepare_transaction_data, 
            #                                             reference_files = data, file_name= 'description')
            #         message = random.choice(accounting_responses.INVITE["invite_transactons_description"])
            #         self.data_stream.system_information_request("accounting", message, follow_up = True)
            #         return
            # else:
            #     data['description'] = []
    
            
        # if not data["description"]:
        #     data["descriptions"] = " ".join([f"{data["account_type"] if data["account_type"] else ""}",f"{data['transaction_type']}"] )

        if not t_type:
            context = data['context']
            for value in context:
                if value in self.VALID_TRANSACTION_TYPES:
                    t_type = value
                    data['transaction_type'].append(value)


        if not t_type or t_type not in self.VALID_TRANSACTION_TYPES:
            print("transmitting message.............to datastream.request_information")
            self.accounting_coordinator.configure(job = 'request', 
                                                pending_action = self._prepare_transaction_data, 
                                                reference_files = data, file_name= 'transaction_type')
            message = random.choice(accounting_responses.REQUEST["request_transaction_type"])
            self.data_stream.system_information_request("accounting", message, follow_up = True)
            return
    
        # verify data extracted from the the lists are date and float objects
        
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
        print()
        print(f"SOURCE -- {__name__} method -- generate_transaction")
        
        self._generate_transaction_number()
        primary, secondary, acc_data = self.verify_accounts(data)

        if primary == 'pending':
            logging.info("Accounting transaction missing primary account.")
            # self.data_stream.display_message("Sorry I couldn't process the primary account.")
            return
        
        primary_code, primary_acc_num = self.get_account_info(primary, by_name=True)
        print(f"primary account to update: {primary}   secondary account:  {secondary} for {txn_type}")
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


        print(f"final  transactio before save -- {primary_transaction}")
        self.data_stream.create_ledger_item("accounting", "transactions", primary_transaction, secondary = secondary_transaction)
        # self.ledger._add_primary_transaction(primary_transaction)
        # self.ledger._add_double_entry_transaction(secondary_transaction)
        self.ledger._save_transaction_ledger()

        # process deposit type after saving to the database. 
        if primary_transaction.transaction_type == 'deposit':
            print("a deposit is detected")
            print(f"account_name = {data['account_name']}")
            for word in data['account_name']:
                if self.balance_sheet.is_income_account(account_name=word):
                    print(f"this is an income deposit and should route to income")
                    self.process_income(primary_transaction, word)
                    break


        response = f"A {primary_transaction.transaction_type} transaction has been recored in thhe amount of ${primary_transaction.transaction_amount}."
        self.data_stream.display_message(f"Type - {primary_transaction.transaction_type} transaction\nAmount - ${primary_transaction.transaction_amount}\nAccount - {primary_transaction.account_code}\n{primary_transaction.description}")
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




    def verify_accounts(self, data, _tcu = 0):
        """ 
        Summary
        -------
        Verifies account names for double‑entry processing. Primary and secondary accounts are identified
        either through direct data extraction or by context clues. 

        Deposits, withdrawls, and transfers are handled seperately with specific rules for account identification. 
       
        Paramaters:
        ----------
        data: dict
            referenced data dictionary from prepare_transaction_data with list values.
        _tcu: int
            internal recurrence counter to end loops

        Yields
        ------
        primary: str
            primary account name for primary transactions
        secondary: str
            secondary account name for double entry transactions

        Notes
        -----
        - default primary account is stored in user data (typically checking)
        - If account names cannot be identified a follow up messages requessts the information
        - Deposits and withdrawls will default to cash if no other account is identified.
        - Transfers will default to cash and the other account identified in the data if no other account is identified.
        - If a transfer is identified with cash and another account, the cash account will be switched to the secondary account to avoid cash being the primary account for transfers.

        """
        primary = None
        secondary = None
        income = False
        print(f"Source:  {self}    method:  verify_accounts")
        print("checking data.......")

        account_data = data

        if not data['account_name']:
            data['account_name'].append('checking')
        
        for word in data['account_name']:
            if self.balance_sheet.is_asset_account(account=word) and primary is None: 
                primary = word 
            if self.balance_sheet.is_expense_account(account_name = word) and secondary is None: 
                secondary = word 
            elif self.balance_sheet.is_income_account(account_name = word) and secondary is None:
                secondary = word
                income = True
            elif self.balance_sheet.is_liability_account(account_name = word) and secondary is None:
                secondary = word
            elif self.balance_sheet.is_equity_account(account_name=word) and secondary is None:
                secondary = word
        
        print(f"After account checcks primary {primary}  secondary  {secondary}")
        if primary is None:
            print("no primary account found in data, checking transaction type for defaults")
            primary = self.primary_account
        print("resetting primary and secondary accounts")
        print(f" primary {primary}  secondary  {secondary}")
        if 'deposit' in data['transaction_type'] or 'withdrawal' in data['transaction_type']:
            secondary = 'cash'
            if 'cash' not in data['account_name']:
                data['account_name'].append('cash')



        if 'deposit' in data['transaction_type']:
            if not any(w in data['account_name'] for w in ["checking", "savings", "business"]):                
                data['account_name'].append(self.primary_account)
                
            if income:
                if 'account_type' in data and (not data['account_type'] or'income' not in data['account_type']):
                    data['account_type'].append('income')
                    print()
                    print("this is a deposit transaction, checking for account name defaults........")
                    primary = self.primary_account if not primary else primary
                    if not secondary:
                        secondary = 'cash'
            
            if not income:
                for word in data['context']:
                    if word in ['income', 'incomes', 'salary', 'salaries', 'taxes', 'tax', 'interest', 'pay', 'payday', 'paycheck', 'revenue', 'revenues', 'sale', 'sales', 'pay day', 'pay check']:
                        if 'account_type' in data and (not data['account_type'] or 'income' not in data['account_type']):
                            data['account_type'].append('income')
                            income = True
                            break
                # if 'account_type' in data and data['account_type']:
                #     if data['account_type'][0] in ['income', 'cash_transfer']:
                #         secondary = 'cash'
                #         income = True
                #         if 'cash' not in data['account_name']:
                #             data['account_name'].append('cash')

            if not income:
                print(f" The length of te accounts data is {repr(len(data['account_name']))}")
                print("preparing cache..............")
                # cache = {"data": data, 'slot': self._prepare_transaction_data}
                print("transmitting message.............to datastream.request_information")
                self.accounting_coordinator.configure(pending_action = self._prepare_transaction_data, 
                                                reference_files = data, file_name= 'account_name', 
                                                message_log ={'confirmation': 'confirm_income_deposit'} )
                message = accounting_responses.get_message_context(request = {'confirmation': 'confirm_income_deposit'})                            
                self.data_stream.system_information_request("accounting", message, follow_up = True)
                return 'pending', None, None

            
            if income and  0 < len(data['account_name']) < 3:
                print(f" The length of te accounts data is {repr(len(data['account_name']))}")
                print("preparing cache..............")
                # cache = {"data": data, 'slot': self._prepare_transaction_data}
                print("transmitting message.............to datastream.request_information")
                self.accounting_coordinator.configure(pending_action = self._prepare_transaction_data, 
                                                reference_files = data, file_name= 'account_name', 
                                                message_log ={'confirmation': 'confirm_income_deposit'} )
                message = accounting_responses.get_message_context(request = {'confirmation': 'confirm_income_deposit'})                            
                self.data_stream.system_information_request("accounting", message, follow_up = True)
                return 'pending', None, None
            
            if not secondary:
                secondary = 'cash'

                # else:
                #     for word in data['context']:
                #         if word in ['income', 'incomes', 'salary', 'salaries', 'taxes', 'tax', 'interest', 'pay', 'payday', 'paycheck', 'revenue', 'revenues', 'sale', 'sales', 'pay day', 'pay check']:
                #             if 'cash' not in data['account_name']:
                #                 data['account_name'].append('cash')
                #         else:
                #             print(f" The length of te accounts data is {repr(len(data['account_name']))}")
                #             print("preparing cache..............")
                #             # cache = {"data": data, 'slot': self._prepare_transaction_data}
                #             print("transmitting message.............to datastream.request_information")
                #             self.accounting_coordinator.configure(pending_action = self._prepare_transaction_data, 
                #                                             reference_files = data, file_name= 'account_name', 
                #                                             message_log ={'confirmation': 'confirm_income_deposit'} )
                #             message = accounting_responses.get_message_context(request = {'confirmation': 'confirm_income_deposit'})                            
                #             self.data_stream.system_information_request("accounting", message, follow_up = True)
                #             return 'pending', None, None
        if not primary:
            primary = self.primary_account

        if 'transfer' in data['transaction_type']:

            accounts = data['account_name']
            primary = None
            secondary = None

            # 1. Try dependency-based extraction
            deps = data.get('dependencies', {})
            dep_items = list(deps.items())  # preserves order: [(word, dep), ...]

            for i, (word, dep) in enumerate(dep_items):
                if dep == 'from' and i + 1 < len(dep_items):
                    candidate = dep_items[i + 1][0]
                    if candidate in accounts:
                        primary = candidate

                if dep == 'to' and i + 1 < len(dep_items):
                    candidate = dep_items[i + 1][0]
                    if candidate in accounts:
                        secondary = candidate

            # 2. Fallback to positional accounts
            if  len(accounts) > 0:
                primary = accounts[0]

            if len(accounts) > 1:
                secondary = accounts[1]

        if primary is None: 
            primary = self.primary_account
        if secondary is None:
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
    

    def finalize_job(self, response:str):
        print("Finallizing job............")
        user_response = response.lower().strip()
        parts = []

        start = 0

        for index, char in enumerate(user_response):
            if char == ' ':
                word = user_response[start:index]
                parts.append(word)
                start = index + 1
        if start < len(user_response):
            parts.append(user_response[start:])

        pending_data = self.accounting_coordinator.reference_files


        if not pending_data:
            logging.error(f"SOURCE {__name__} method -- finalize_update folder updae error")
            self.data_stream.display_message("I was not able to access the files, please retry your request.")
            self.data_stream.finalize_updatae(notification = "update failed - resetting")
            return
        
        print(f"Reference files:  {pending_data}")
        print("User data", user_response)

        folder = self.accounting_coordinator.file_name
        if isinstance(folder, list):
            for name in parts:
                pending_data['context'].append(name)
            self.accounting_coordinator.pending_action(pending_data)
            return
        
        else:
            if folder not in pending_data:
                pending_data[folder] = []

        if response:
            pending_data[folder].append(response)
        else:
            logging.error(f"SOURCE {__name__} method -- finalize_update no response")
            self.data_stream.display_message("There is no response, I'm unable to complete the process.")
            self.data_stream.finalize_updatae(notification = "update failed - resetting")
            return
        
        self.accounting_coordinator.pending_action(pending_data)

        # try:
        #     value = prep.account_context(files = user_response, folder = folder)
        # except ValueError:
            # logging.error(f"SOURCE -- {__name__} unable to get folder from coordinator")
            # self.data_stream.display_message("I couldn't access the orginal information, could you try again please.")
            # self.data_stream.finalize_update(notification = "process cancelled")
       
        # if value and folder is not None:
        #     if value not in pending_data[folder]:
        #         pending_data[folder].append(value)
        # else:
            # logging.error(f"SOURCE {__name__} method -- finalize_update folder updae error")
            # self.data_stream.display_message("I was not able to access the files, please retry your request.")
            # self.data_stream.finalize_updatae(notification = "update failed - resetting")
            # return
        # print(f"The found value is: {value}")
        # print("Printing th oringal data after update:")
        # print(pending_data)
    
        # self.accounting_coordinator.pending_action(pending_data)
    
    
    def follow_up(self, response:str):
        if not response:
            finalize = self.accounting_coordinator.pending_action
            finalize(data, _tcu =3)
        if self.accounting_coordinator.job and self.accounting_coordinator.job == "update":
            folder = self.accounting_coordinator.file_name
            data = self.accounting_coordinator.reference_files
            data[folder] = [response.lower()]
            finalize = self.accounting_coordinator.pending_action
            finalize(data)
        else:
            logging.debug(f"SOURCE -- {__name__} method -- follow_up : no data in coordinator")
            self.data_stream.display_message("The coordinator has lost track of the information")
            self.data_stream.finalize_update(notification = "update failed - system resetting")
            return


    
    def get_follow_up(self, confirmed : bool):
        print(f"Source:  {self}    method:  get_follow_up")
        context = self.accounting_coordinator.message_log
        print("the context message request stored in the coordinator:")
        print(f"confirmation received in accounting -- {confirmed}")
        print(context)
        if confirmed:
            message = accounting_responses.get_confirmation_message(context, 'accounting')
            self.data_stream.system_information_request("accounting",  message, follow_up = True)
        else:
            message = "I'm not sure what to do if it's not confirmed."
            self.data_stream.system_information_request("accounting",  message, follow_up = True)
            # follow_up = SystemResponse('accounting', response = message,
            #                              preferred = True, follow_up = True)
            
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
        self.classification = classification
        self.account_transactions:Dict[str, List[Transaction]] = field(default_factory=dict)

    def __str__(self):
        account_string = f"account_number: {self.account_number}, account_name: {self.account_name}, account_code: {self.account_code}, type: {self.account_type}, balance: {self.account_balance}, display: {self.display_name}, classification: {self.classification}"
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



@dataclass
class Bill:
    identifier: int
    name: str
    payment_method: str 
    payment: float
    due_date: date | None = None
    tag: str = None
    expense_type: str = '' 
    is_recurring: bool = True
    status: str = ''
    routing: str = None
    auto_pay: bool = False
    recurrence: str = None  # "monthly", "weekly", etc.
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
    tag: str
    classification: str
    net_amount: float
    gross_amount: float
    tax_amount: float 
    recurrence: str
    payment_method: str 
    routing: str
    status: str
    first_occurrence: date 
    next_occurrence: date 
    source_creation: date      
    auto_deposit: bool = False
    is_recurring: bool = True
    recurrence_interval: int = 0

    occurrences : dict = field(default_factory=dict)
    

    def _get_log_(self):
        return { 

                'income_id': self.income_id, 'source': self.source, 'tag': self.tag,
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
        print("Projecting incomes!!!")
        print(self.recurrence)
        print(self.first_occurrence)
        print(self.next_occurrence)
        print(self.source_creation)
        if recurrence == 'monthly':
            # Determine next month/year
            if today.month < 12 or self.first_occurrence.month > today.month:
                month = today.month + 1
                year = today.year
            else:
                month = 1
                year = today.year + 1

            anchor_day = int(self.first_occurrence.day) if self.first_occurrence else today.day
            self.occurrences[f"{self.next_occurrence.strftime('%B')} Income"] = self.next_occurrence
        
            
        # elif recurrence == 'weekly':
        #     print("the income is weekly")

        #     print("starts next month")
        #     print(self.next_occurrence)
        #     print(self.next_occurrence.month)
        #     print(type(self.next_occurrence.month))
        #     if today.month  == (self.next_occurrence.month -1):
            
        #         i = self.next_occurrence.day
        #         year = self.next_occurrence.year
        #         month = self.next_occurrence.month
        #         last_day = monthrange(year, month)[1]
        #         index = 1
        #         print(f"final occurnce info:  day: {i} -- year: {year} -- month: {month} -- last day: {last_day}")
        #     elif today.month == self.source_creation.month and today.year == self.source_creation.year:
        #         i = self.source_creation.day
        #         year = today.year
        #         month = today.month 
        #         last_day = monthrange(year, month)[1]
        #         index = 1
        #         print(f"final occurnce info:  day: {i} -- year: {year} -- month: {month} -- last day: {last_day}")


        #     while i <= last_day:
        #         occurrence_date = date(year, month, i)
        #         print(f"occurrence date:  {occurrence_date}")
        #         if occurrence_date >= today:
        #             self.occurrences[f"income {str(index)}"] = occurrence_date
        #             index += 1
        #         i += 7
        #     print(f"Income Ocuurrences:   {self.occurrences}")
        elif recurrence == 'weekly':
            print("the income is weekly")

            # Always define these first so nothing crashes
            start = today
            year = today.year
            month = today.month
            i = today.day
            last_day = monthrange(year, month)[1]
            index = 1

            # If it actually starts next month
            if today.month == (self.next_occurrence.month - 1) and today.year == self.next_occurrence.year:
                print("starts next month")
                start = self.next_occurrence
                year = start.year
                month = start.month
                i = start.day
                last_day = monthrange(year, month)[1]
                index = 1
            elif today.month == self.next_occurrence.month and today.year == self.next_occurrence.year:
                print("starts this month from next occurrence")
                start = self.next_occurrence
                year = start.year
                month = start.month
                i = start.day
                last_day = monthrange(year, month)[1]
                index = 1

            print(f"loop starting at {year}-{month}-{i}, start={start}")

            while i <= last_day:
                occurrence_date = date(year, month, i)
                print(f"occurrence date: {occurrence_date}")

                if occurrence_date >= start:
                    self.occurrences[f"income {index}"] = occurrence_date
                    index += 1

                i += 7

        elif recurrence == "bi-weekly":
            year = today.year
            month = today.month
            last = monthrange(year, month)[1]
            i = self.first_occurrence.day
            index = 1

            while i <= last:
                self.occurrences[f"income {str(index)}"] = date(year, month, i)
                i += 14
                index += 1

        elif recurrence == "bi-monthly":
            year = today.year
            month = today.month
            self.occurrences[f"income {1}"] = date(year, month, 1)
            self.occurrences[f"income {2}"] = date(year, month, 15)

    def calculate_next_occurrence(self):
        from calendar import monthrange
        from datetime import timedelta, date
        today = date.today()
        
        
        recurrence = (self.recurrence or "").lower()
        print(f"checking next occurrence -- {self.next_occurrence}")
        if self.next_occurrence > today:
            print("next occurrence is already in the future.")
            return
        
        if recurrence == 'weekly':

            while self.next_occurrence < today: 
                self.next_occurrence += timedelta(days=7)
            first = self.next_occurrence 
            # if self.next_occurrence.month == today.month and self.next_occurrence.year == today.year:
            #     while self.next_occurrence < today:
            #         self.next_occurrence += timedelta(days=7)

            while True: 
                prev = first - timedelta(days=7) 
                print()
                if prev.month != first.month: 
                    break 
                first = prev 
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
            self.calculate_next_occurrence()
            self.project_incomes()



