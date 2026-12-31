
import traceback

from ..accounting import accounting2 as acc 
from ..accounting.budget_data import SpendingCategory
from ..accounting.budget_data import Allocation

#from core import accounting as acc
from tkinter import filedialog
from datetime import datetime, date
import sqlite3
import logging



logging.basicConfig(
    filename='dreamscape_db.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def get_filename(month=None, year=None):
    if month is None:
        month = datetime.datetime.now().strftime('%B')
    if year is None:
        year = datetime.datetime.now().year
    return f'{month}_{year}.xlsx'




def load_transactions_db(limit = 50, offset = None, starting_date = None,  primary = 1):
    conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\ledger.db')
    c = conn.cursor()
    transactions = []
    last_date = None
    

    try:
        print("Attempting to load transaction_data...")
        print("setting parameters........")
        print(f"primary: {primary}, limit: {limit}, starting_date: {starting_date}")
        if not starting_date:
            print()
            print("initial load detected.......")

            c.execute('''SELECT * FROM transactions 
                      WHERE is_primary = ?  
                    ORDER BY transaction_date DESC LIMIT  ?''', (primary, limit))
            data = c.fetchall()
        else:
            
            c.execute('''SELECT * FROM transactions
                        WHERE is_primary = ?
                        AND transaction_date < ?
                        ORDER BY transaction_date DESC
                        LIMIT  ?
                        ''', (primary, starting_date, limit))
            data = c.fetchall()
        if not data:
            print('no transactions found.....')
            logging.error("No transactions found", exc_info=True)
            conn.close()
            return transactions, last_date
      
    
        for row in data:
            transaction_number, transaction_type, transaction_date, transaction_amount, transaction_classifier, description, account_code, is_primary =row

            transaction = acc.Transaction(
                transaction_number=transaction_number,
                transaction_type=transaction_type.strip(),
                transaction_date=datetime.strptime(transaction_date, "%Y-%m-%d").date(),
                transaction_amount=transaction_amount,
                transaction_classifier=transaction_classifier.strip(),
                description=description.strip(),
                account_code=account_code.strip()
  

            )
  
            transactions.append(transaction)
       
        last_date = transactions[-1].transaction_date

    except Exception as e:
        print(type(e), e)
        print("This error occurred when reading load transactions in the database")
        logging.error("Could not load database", exc_info=True)

        conn.close()
        return transactions, last_date
    finally:
        conn.close()
    return transactions, last_date
    
    

def load_accounts_db():
    conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\ledger.db')
    c = conn.cursor()
    my_accounts = []
    try:
        c.execute('SELECT * FROM accounts')
        data = c.fetchall()
        if not data:
            print('no accounts found.....')
            print('returning accounts instance.......')
            logging.error("No accounts found", exc_info=True)
            return my_accounts


        for row in data:
            account_number, account_name, account_code, account_type, account_balance, display_name, classification = row
       
            account = acc.Accounts(account_number = account_number, 
                                   account_name = account_name.strip(), 
                                   account_code = account_code.strip(), 
                                   account_type = account_type.strip(), 
                                   account_balance = account_balance,
                                   display_name = display_name.strip(),
                                   classification=classification.strip())
            
            
            my_accounts.append(account)
 
        
    except Exception as e:
        print("Database Load Error --", type(e), e)
        logging.error("Could not load database", exc_info=True)
        conn.close()
        return my_accounts
    finally:
        conn.close()

    return my_accounts
    



def write_accounts_db(accounts):
    conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\ledger.db')
    c = conn.cursor()   
    try:
            for account in accounts:
                c.execute('''
                    UPDATE accounts
                    SET account_balance = ?
                    WHERE account_number = ?
                ''', (
                    account.account_balance,
                    account.account_number
                ))
       
            conn.commit()
    except Exception as e:
        print("Account Write Error --", type(e), e)
        logging.error("Could not write accounts table", exc_info=True)
    finally:
        conn.close()

def write_transactions_to_db(ledger, primary = None):
    conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\ledger.db')
    c = conn.cursor()
    is_primary = primary if primary is not None else 1
    try:
        for transaction in ledger:
            # Check if the transaction already exists
            c.execute("SELECT transaction_number FROM transactions WHERE transaction_number = ? AND transaction_classifier = ?", 
                      (transaction.transaction_number,transaction.transaction_classifier))
            existing_transaction = c.fetchone()
            
            if existing_transaction:
                # Update the existing transaction
                c.execute("""
                    UPDATE transactions
                    SET transaction_type = ?, transaction_date = ?, transaction_amount = ?, transaction_classifier = ?, description = ?, account_code  = ?
                    WHERE transaction_number = ? AND transaction_classifier = ?
                """, (
                    transaction.transaction_type,
                    transaction.transaction_date.isoformat(),
                    transaction.transaction_amount,
                    transaction.transaction_classifier,
                    transaction.description,
                    transaction.account_code,
                    transaction.transaction_number,  # This is the WHERE clause value
                    transaction.transaction_classifier
                    
                    
                ))
            else:
                # Insert a new transaction
                c.execute('''
                    INSERT INTO transactions (
                        transaction_number, 
                        transaction_type, 
                        transaction_date, 
                        transaction_amount, 
                        transaction_classifier, 
                        description,
                        account_code,
                        is_primary
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    transaction.transaction_number,
                    transaction.transaction_type,
                    transaction.transaction_date,
                    transaction.transaction_amount,
                    transaction.transaction_classifier,
                    transaction.description,
                    transaction.account_code,
                    is_primary
                ))

        conn.commit()

    except Exception as e:
        print("Transaction Write Error:", type(e), e)
        logging.error("Could not write transactions table", exc_info=True)
        c.execute("SELECT transaction_number FROM transactions WHERE transaction_number = ?", (transaction.transaction_number,))
        conflicting_value = c.fetchone()
        if conflicting_value:
            logging.error(f"Conflicting transaction number: {conflicting_value[0]}")
    finally:
        conn.close()

   
   
def save_fixed_expenses (bills_dict, filename=r'C:\Users\zdrec\projects\fin_app\app\data\bills.txt'):
    try:
        with open(filename, 'w') as file:
            for entry_name, entry_widgets in bills_dict.items(): #files.file_manager.monthly_expense_widget.items():
                amount = entry_widgets['amount']
                day = entry_widgets['date']
                status = entry_widgets['status']

                file.write(f"{entry_name},{amount},{day},{status}\n")
    except Exception as e:
        print("Error saving fixed expenses:", type(e), e)
        logging.error("Could not save fixed expenses", exc_info=True)
        

def load_fixed_expenses(filename=r'C:\Users\zdrec\projects\fin_app\app\data\bills.txt'):
    my_bills = {}
    try:
        with open(filename, 'r') as file:
            for line in file:
                entry_name, amount, day, status = line.strip().split(',')
                my_bills[entry_name] = {'amount': amount, 'day': day, 'status': status}
    except FileNotFoundError:
        print('File does not exist')
        logging.error("File not found", exc_info=True)
    except Exception as e:
        print("Error loading fixed expenses:", type(e), e)
        logging.error("Could not load fixed expenses", exc_info=True)

    return my_bills

def load_expense_db(filename=r'C:\Users\zdrec\projects\fin_app\app\accounting\ledger.db'):
    conn = sqlite3.connect(filename)
    c = conn.cursor()
    monthly_bills = []
    try:
        c.execute('SELECT * FROM bills')
        data = c.fetchall()
        if not data:
            print('no bills found.....')
            print('returning bills instance.......')
            logging.error("No bills found", exc_info=True)
            return monthly_bills

   
        for row in data:
            identifier, name, payment_method, payment, due_date, tag, expense_type, is_recurring, \
            status, routing, auto_pay, recurrence,  recurrence_interval, initial_due_date, grouping = row

            if is_recurring == 1:
                is_recurring = True
            else:
                is_recurring = False
            if auto_pay == 1:
                auto_pay = True
            else:
                auto_pay = False
            if routing == '':
                routing = None
            if tag == '':
                tag = None
            if recurrence == '':
                recurrence = None

            print(f"name {name} -- payment_method {payment_method} -- expesne type {expense_type} -- stauts {status} -- routing {routing}")
            account = acc.Bill(identifier = identifier, 
                                   name = name.strip(),
                                   payment_method = payment_method.strip(), 
                                   payment = payment, 
                                   due_date = datetime.strptime(due_date, '%Y-%m-%d').date() if due_date else None,
                                   expense_type = expense_type.strip(),
                                   is_recurring = is_recurring,
                                   status = status.strip(),
                                   routing = routing.strip() if routing else None,
                                   auto_pay = auto_pay,
                                   recurrence = recurrence,
                                   tag = tag,
                                   recurrence_interval = recurrence_interval,
                                   initial_due_date = datetime.strptime(initial_due_date, '%Y-%m-%d').date() if initial_due_date else None, 
                                   grouping= grouping if grouping else None
                                   
                                   )
            account.set_due_dates()
            monthly_bills.append(account)
    except Exception as e:
        print("Database Load Error for expenses --", type(e), e)
        logging.error("Could not load expense database", exc_info=True)
        conn.close()
    finally:
        conn.close()

    return monthly_bills


def write_expense_db(expenses, file = r'C:\Users\zdrec\projects\fin_app\app\accounting\ledger.db'):
    conn = sqlite3.connect(file)
    c = conn.cursor()   

    try:
        for expense in expenses:
            # Check if the transaction already exists
            c.execute("SELECT identifier FROM bills WHERE identifier = ?", 
                      (expense.identifier,))
            existing_expenses = c.fetchone()
            print(existing_expenses)
            
            if existing_expenses:
                # Update the existing transaction
                c.execute("""
                    UPDATE bills
                    SET name = ?, payment_method = ?, payment = ?, due_date = ?, tag = ?, expense_type = ?, 
            is_recurring = ?, status = ?, routing = ?, auto_pay = ?, recurrence = ?,  recurrence_interval = ?, initial_due_date = ?, grouping = ?  WHERE identifier = ?
       """, (
                    expense.name,
                    expense.payment_method,
                    expense.payment,
                    expense.due_date.isoformat(),
                    expense.tag,
                    expense.expense_type,
                    expense.is_recurring,
                    expense.status,
                    expense.routing,
                    expense.auto_pay,
                    expense.recurrence,
                    expense.recurrence_interval,
                    expense.identifier,
                    expense.initial_due_date.isoformat(),
                    expense.grouping
                     
                    
                ))
            else:
                c.execute('''
                        INSERT INTO bills (
                            identifier, 
                            name, 
                            payment_method, 
                            payment, 
                            due_date,
                            tag,
                            expense_type,
                            is_recurring,
                            status,
                            routing,
                            auto_pay,
                            recurrence,
                            recurrence_interval,
                            initial_due_date,
                            grouping
                            
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        expense.identifier,
                        expense.name,
                        expense.payment_method,
                        expense.payment,
                        expense.due_date.isoformat(),
                        expense.tag,
                        expense.expense_type,
                        expense.is_recurring,
                        expense.status,
                        expense.routing,
                        expense.auto_pay,
                        expense.recurrence,
                        expense.recurrence_interval,
                        expense.initial_due_date.isoformat(),
                        expense.grouping
                        
 

                    ))

                conn.commit()
    except Exception as e:
        print(f"Error saving expense: -- {type(e).__name__}: {e}")
        logging.error("Could not save expense", exc_info=True)
        c.execute("SELECT identifier FROM bills WHERE identifier = ?", (expense.identifier,))
        conflicting_value = c.fetchone()
        if conflicting_value:
            print(f"Conflicting expense number: {conflicting_value[0]}")
            logging.error(f"Conflicting expense number: {conflicting_value[0]}")
    finally:
        conn.close()
    


def load_income_db(file = r'C:\Users\zdrec\projects\fin_app\app\accounting\ledger.db'):
    conn = sqlite3.connect(file)
    c = conn.cursor()
    c.row_factory = sqlite3.Row
    incomes = []
    try:
        c.execute('SELECT * FROM income_source')
        data = c.fetchall()
        if not data:
            logging.info('No income found.....')
            return incomes

        incomes = []
        for row in data:
            income_id, source, classification, net_amount, gross_amount, tax_amount, \
            recurrence, payment_method, routing, is_recurring, status, next_occurrence, auto_deposit, recurrence_interval, first_occurrence, source_creation, tag = row
       
            income_account = acc.IncomeSource(income_id = income_id, 
                                   source = source.strip(),
                                   tag = tag.strip(),
                                   classification = classification.strip(), 
                                   gross_amount = gross_amount,
                                   net_amount = net_amount,  
                                   tax_amount = tax_amount,
                                   recurrence = recurrence.strip(),
                                   payment_method = payment_method.strip(),
                                   routing = routing.strip(),
                                   status = status.strip(),
                                   first_occurrence= datetime.strptime(first_occurrence, '%Y-%m-%d').date() if first_occurrence else None,
                                   next_occurrence = datetime.strptime(next_occurrence, '%Y-%m-%d').date() if next_occurrence else None,
                                   source_creation = datetime.strptime(source_creation, '%Y-%m-%d').date() if source_creation else None,
                                   is_recurring = is_recurring,
                                   auto_deposit = auto_deposit,
                                   recurrence_interval = recurrence_interval,
                                
                                   )

            
            incomes.append(income_account)
            income_account.generate_income_occurrences()
        
    except Exception as e:
        print("Income Load Error:", type(e), e)
        logging.error("Could not load income table", exc_info=True)
        traceback.print_exc()
        
        conn.close()
    finally:
        conn.close()
    # income_account.generate_income_occurrences()
    print(incomes)
    print("occurrences:")
    return incomes

def write_income_db(incomes, file = r'C:\Users\zdrec\projects\fin_app\app\accounting\ledger.db'):
    conn = sqlite3.connect(file)
    c = conn.cursor()   


    try:
        for income in incomes:
            # Check if the transaction already exists
            c.execute("SELECT income_id FROM income_source WHERE income_id = ?", 
                      (income.income_id,))
            existing_incomes = c.fetchone()
     
            
            if existing_incomes:
                # Update the existing transaction
                c.execute("""
                    UPDATE income_source
                    SET source = ?, tag, classification = ?, net_amount = ?, gross_amount = ?, tax_amount = ?,  payment_method = ?, routing = ?, is_recurring = ?, status = ?, next_occurrence = ?, auto_deposit = ?, recurrence = ?, recurrence_interval = ?, first_occurrence = ?, source_creation = ?, tag = ?  WHERE income_id = ?
       """, (
                    income.source,
                    income.classification,
                    income.net_amount,
                    income.gross_amount,
                    income.tax_amount,
                    income.payment_method if income.payment_method else '',
                    income.routing if income.routing else '',
                    income.is_recurring,
                    income.status,
                    income.next_occurrence.isoformat() if income.next_occurrence else None,
                    income.auto_deposit,
                    income.recurrence,
                    income.recurrence_interval,
                    income.first_occurrence.isoformat() if income.first_occurrence else None,  
                    income.source_creation.isoformat() if income.source_creation else None,
                    income.tag if income.tag else '',
                    income.income_id
                    
                ))
            else:
                c.execute('''
                        INSERT INTO income_source (
                            income_id, 
                            source,
                            classification, 
                            net_amount, 
                            gross_amount, 
                            tax_amount,
                            payment_method,
                            routing,
                            is_recurring,
                            status,
                            next_occurrence,
                            auto_deposit,
                            recurrence,
                            recurrence_interval,
                            first_occurrence,
                            source_creation, 
                            tag
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        income.income_id,
                        income.source,
                        income.classification,
                        income.net_amount,
                        income.gross_amount,
                        income.tax_amount,
                        income.payment_method,
                        income.routing,
                        income.is_recurring,
                        income.status,
                        income.next_occurrence.isoformat() if income.next_occurrence else None,
                        income.auto_deposit,
                        income.recurrence,
                        income.recurrence_interval,
                        income.first_occurrence.isoformat() if income.first_occurrence else None,
                        income.source_creation.isoformat() if income.source_creation else None, 
                        income.tag if income.tag else ''
                    
                    ))
                conn.commit()
    except Exception as e:
        print("Income Write Error:", type(e), e)
        logging.error("Could not write income table", exc_info=True)
        c.execute("SELECT income_id FROM income_source WHERE income_id = ?", (income.income_id,))
        conflicting_value = c.fetchone()
        if conflicting_value:
            logging.error(f"Conflicting income number: {conflicting_value[0]}")
            print(f"Conflicting income number: {conflicting_value[0]}")
    finally:
        conn.close()


        
# function to save projected income to a text file. Overwrites old file
def save_goal_to_file(data: dict, filename=r'C:\Users\zdrec\projects\fin_app\app\data\saving_goals.txt'):
    try:
        with open(filename, 'w') as file:
                amount = data['amount']
                target = data['target']
                category = data['category']
                date = data['date']      
                file.write(f"{target}, {amount}, {category}, {date}\n")
    except Exception as e:
        print(f"Error saving goal: {type(e).__name__}: {e}")
        logging.error("Could not save goal", exc_info=True)


# functo to import projected income from text file
def load_goal_from_file(filename=r'C:\Users\zdrec\projects\fin_app\app\data\saving_goals.txt'):
    print("loading goal data from file...")
    data = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                target, amount, category, date = line.strip().split(',')
                data.append({'category': category, 'target': target, 'amount': amount, 'date': date})
    except FileNotFoundError:
        print('File does not exist')
        logging.error("File not found", exc_info=True)
        return {}
    print(f"goal data :: {data}")
    return data
    

def load_allocations_from_file(filename = r'C:\Users\zdrec\projects\fin_app\app\data\allocations.txt'):
    my_allocations = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                name, frequency, necessity, amount = line.strip().split(',')
                allocation = {'name': name, 'frequency': frequency, 'necessity': necessity, 'amount': amount}
                my_allocations.append(allocation)
    except FileNotFoundError:
        print('file does not exist...')
        logging.error("File not found", exc_info=True)
    return my_allocations



def save_allocations_to_file(allocations, filename=r'C:\Users\zdrec\projects\fin_app\app\data\allocations.txt'):
    if not allocations:
        return False  # caller decides what to do
    try:
        with open(filename, 'w') as file:
            for item in allocations:
                name = item['name']
                frequency = item['frequency']
                necessity = item['necessity']
                amount = item['amount']
                file.write(f"{name},{frequency},{necessity},{amount}\n")
        return True
    except Exception as e:
        print(f"Save failed: {e}")
        logging.error("Could not save allocations", exc_info=True)
        return False

def load_monthly_update_flag(filename = r'C:\Users\zdrec\projects\fin_app\app\data\monthly_update_flag.txt'):
    try:
        with open(filename, 'r') as file:
            flag = file.read().strip()
            return datetime.strptime(flag, '%Y-%m-%d').date()
    except FileNotFoundError:
        print('file does not exist...')
        logging.error("File not found", exc_info=True)
        return None
    
def save_monthly_update_flag(date, filename = r'C:\Users\zdrec\projects\fin_app\app\data\monthly_update_flag.txt'):
    try:
        with open(filename, 'w') as file:
                file.write(date.strftime('%Y-%m-%d'))
    except Exception as e:
        print(f"Error saving monthly update flag: {e}")
        logging.error("Could not save monthly update flag", exc_info=True)


def load_categories_db():
    conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\budget.db')
    c = conn.cursor()
    my_spending = []
    try:
        c.execute('SELECT * FROM spending_category')
        data = c.fetchall()
        if not data:
            print('no categories found.....')
            print('returning categories instance.......')
            logging.error("No categories found", exc_info=True)
            return my_spending


        for row in data:
            category_id, category, spending_limit, spending_total, account_id, account_name, creation_date, parent_id = row
       
            account = acc.Accounts(category_id = category_id, 
                                   category = category.strip(), 
                                   spending_limit = spending_limit, 
                                   spending_total = spending_total, 
                                   account_id = account_id,
                                   account_name = account_name.strip(),
                                   creation_date=datetime.strptime(creation_date, '%Y-%m-%d').date() if creation_date else None,
                                   parent_id = parent_id)
            
            my_spending.append(account)
 
        
    except Exception as e:
        print("Database Load Error --", type(e), e)
        logging.error("Could not load database", exc_info=True)
        conn.close()
        return my_spending
    finally:
        conn.close()

    return my_spending
    



def write_categories_db(categories):
    conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\budget.db')
    c = conn.cursor()   
    try:
        for account in categories:
            # Check if the transaction already exists
            c.execute("SELECT category_id FROM spending_categories WHERE category_id = ?", 
                      (categories.category_id))
            existing_categories = c.fetchone()
            
            if existing_categories:
                # Update the existing transaction
                c.execute("""
                    UPDATE spending_category
                    SET category = ?, spending_limit = ?, spending_total = ?, frequency', 'neccessity', account_routing  = ?, creation_date = ?, parent_id = ?, routing_id = ? 
                    WHERE category_id = ? 
                """, (
                    account.category,
                    account.spending_limit,
                    account.spending_total,
                    account.frequency,
                    account.neccessity,
                    account.account_name,
                    account.creation_date,
                    account.parent_id,
                    account.account_id,
                    account.category_id
                ))
            else:
                c.execute("""INSERT into spending_categories (
                    category_id, 
                    category, 
                    spending_limit,
                    spending_total, 
                    frequency,
                    neccessity,
                    account_routing,
                    creation_date,
                    parent_id
                    account_id,  
                          ) values (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    account.category_id,
                    account.category,
                    account.spending_limit,
                    account.spending_total,
                    account.frequency,
                    account.neccessity,
                    account.account_name,
                    account.creation_date,
                    account.parent_id,
                    account.account_id,
                ))

        conn.commit()
    except Exception as e:
        print("Account Write Error --", type(e), e)
        logging.error("Could not write categories table", exc_info=True)
    finally:
        conn.close()


def load_allocations_db():
    conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\budget.db')
    c = conn.cursor()
    my_allocations = []
    try:
        c.execute('SELECT * FROM allocations')
        data = c.fetchall()
        if not data:
            print('no allocations found.....')
            print('returning allocations instance.......')
            logging.error("No allocations found", exc_info=True)
            return my_allocations

        for row in data:
            allocation_id, name, spending_limit, spending_total, frequency, neccessity, account_routing,  category_id, routing_id = row
       
            account = acc.Accounts(allocation_id = allocation_id, 
                                   name = name.strip(),
                                   spending_limit = spending_limit, 
                                   spending_total = spending_total,  
                                   frequency = frequency.strip(),
                                   neccessity = neccessity.strip(),
                                   account_routing = account_routing.strip(),
                                   category_id=category_id,
                                   routing_id = routing_id,)
                                   
            
            my_allocations.append(account)
 
        
    except Exception as e:
        print("Database Load Error --", type(e), e)
        logging.error("Could not load database", exc_info=True)
        conn.close()
        return my_allocations
    finally:
        conn.close()

    return my_allocations
    

def write_allocations_db(allocations):
    conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\budget.db')
    c = conn.cursor()   

    try:
        for account in allocations:
            # Check if the transaction already exists
            c.execute("SELECT allocation_id FROM allocations WHERE allocation_id = ?", 
                      (allocations.allocation_id))
            existing_allocations= c.fetchone()
            
            if existing_allocations:
                # Update the existing transaction
                c.execute("""
                    UPDATE allocations
                    SET name = ?, spending_limit = ?, spending_total = ?, frequency = ?, neccessity = ?,  account_routing  = ?, category_id = ?, routing_id = ?  
                    WHERE category_id = ? 
                """, (
                    account.name,
                    account.spending_limit,
                    account.spending_total,
                    account.frequency,
                    account.neccessity,
                    account.account_routing,
                    account.category_id,
                    account.routing_id,
                    account.allocation_id
                ))
            else:
                c.execute("""INSERT into allocations (
                    allocation_id, 
                    name, 
                    spending_limit,
                    spending_total, 
                    frequence,
                    neccessity, 
                    account_routing, 
                    category_id, 
                    routing_Id
                          ) values (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    account.allocation_id,
                    account.name,
                    account.spending_limit,
                    account.spending_total,
                    account.frequency,
                    account.neccessity,
                    account.account_routing,
                    account.category_id,
                    account.routing_id
                ))
        conn.commit()
    except Exception as e:
        print("Allocation Write Error --", type(e), e)
        logging.error("Could not write Allocations table", exc_info=True)
    finally:
        conn.close()


