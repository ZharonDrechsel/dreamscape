from datetime import datetime
import sqlite3


FILES = r'\Users\zdrec\projects\fin_app\app\accounting\ledger.db'

def query_monthly_expenses():
    #Get the current year and month
    now = datetime.now()
    current_year = now.year
    current_month = now.month

    # Connect to the database
    conn = sqlite3.connect(FILES)
    cursor = conn.cursor()

    # Query to sum the amounts of expense transactions for the current month
    try:
        cursor.execute("""
            SELECT SUM(transaction_amount) FROM transactions
            WHERE strftime('%Y', transaction_date) = ? AND strftime('%m', transaction_date) = ? AND account_code LIKE '%05'
        """, (str(current_year), f'{current_month:02d}'))

        result = cursor.fetchone()
        print(result)
    except Exception as e:
        print("no savings to query")
    finally:
        conn.close()
    return result[0] if result[0] is not None else 0.


def query_expense_groups():
    now = datetime.now()
    current_year = now.year
    current_month = now.month

    conn = sqlite3.connect(FILES)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT account_code, transaction_amount
    FROM transactions
    WHERE account_code LIKE '%05'
""")
    rows = cursor.fetchall()

    totals = {}

    for code, amount in rows:
        if code not in totals:
            totals[code] = 0
        totals[code] += amount

    #     cursor.execute(""" SELECT from transactions """)
    #     cursor.execute("""
    #     SELECT SUM(transaction_amount) FROM transactons
    #                 WHERE account_code = 'GRO05' AND is_primary = 1
    #                 """)
    # grocery_result = cursor.fetchone()

    # cursor.execute("""
    #     SELECT SUM(transaction_amount) FROM transactions
    #                 WHERE account_code = 'MIS05' AND is_primary = 1
    #                 """)
    
    # misc_result = cursor.fetchone()
    
    # cursor.execute("""
    #     SELECT SUM(transaction_amount) FROM transactions AND is_primary = 1
    #                 WHERE account_code = 'TRA05'
    #                 """)
    
    # transportation_result = cursor.fetchone()

    
    
    # return grocery_result[0] if grocery_result [0] is not None else 0, misc_result[0] if misc_result [0] is not None else 0, transportation_result[0] if transportation_result [0] is not None else 0
    return totals

# def query_weekly_spending( primary = 1):
#     # select * from column name where 
#     now = datetime.now()
#     current_year = now.year
#     current_month = now.month

#     conn = sqlite3.connect(r'data\financial_data.db')
#     cursor = conn.cursor()


#     cursor.execute("""
#         SELECT SUM(transaction_amount) FROM transactions
#         WHERE strftime('%Y', transaction_date) = ? AND strftime('%m', transaction_date) = ? AND is_primary = ? AND account_code LIKE '%05'
#     """, (str(current_year), f'{current_month:02d}'))
#     new_date = date(2025, 8, 9)
#     new_accounts = acc.Accounts()
#     expenses = []
#     expense_name = []
#     for item in self. distributed_allocated_amounts:
        
        
#         key = item['name']
#         amount = item['amount']
#         account_name, account_code, account_number = new_accounts.get_account_info(key)
#         if account_name == 'no account':
#             account_name = 'miscellaneous'
#             account_code = 'MIS05'

#         print(account_code)
#         cursor.execute("""
#             SELECT SUM(transaction_amount) FROM double_entry
#                 WHERE account_code = ? AND transaction_date BETWEEN ? AND ?
#                     """, (account_code, new_date.strftime('%Y-%m-%d'), self.weekday.strftime('%Y-%m-%d')))

        
#         total=cursor.fetchone()
#         expense = { account_code : total }
#         expense_name.append(key)
#         expenses.append(expense)
    
#     seen = set()
#     unique_expenses = []

#     for expense in expenses:
#         for name in expense:
#             if name not in seen:
#                 unique_expenses.append(expense)
#                 seen.add(name)
#     print( unique_expenses )
#     self.weekly_spending = unique_expenses
#     self.display_weekly_spending()

# def process_account_names(self):
#     new_accounts = acc.Accounts()
#     expenses = []
#     for item in self. distributed_allocated_amounts:
        
#         key = item['name']
#         amount = item['amount']
#         account_name, account_code, account_number = new_accounts.get_account_info(key)
#         if account_name == 'no account':
#             account_code = 'MIS05'
    

def monthly_savings( primary = 1):
    # now = datetime.now()
    # current_year = now.year
    # current_month = now.month
    # print(current_year, current_month)

    # conn = sqlite3.connect(r'data\financial_data.db')
    # cursor = conn.cursor()

    # cursor.execute("""
    #     SELECT Sum (transaction_amount) FROM transactions
    #     WHERE transaction_type = 'Deposit' AND account_code = 'SAV01' 
    #     AND strftime('%Y', transaction_date) = ? AND strftime('%m', transaction_date) = ?
    # """, (str(current_year), f'{current_month:02}'))  # Corrected tuple
    # #my_result = cursor.fetchall()
    # savings_result = cursor.fetchone()
    # cursor.execute("""
    #     SELECT transaction_amount FROM transactions
    #     WHERE transaction_type = 'Deposit' AND account_code = 'SAV01' 
    #     AND strftime('%Y', transaction_date) = ? AND strftime('%m', transaction_date) = ?
    # """, (str(current_year), f'{current_month:02}'))  # Corrected tuple
    # saving_all = cursor.fetchall()
    # return savings_result[0] if savings_result[0] is not None else 0.0


    now = datetime.now()
    current_year = str(now.year)
    current_month = f'{now.month:02}'

    conn = sqlite3.connect(FILES)
    cursor = conn.cursor()

    # 1. Direct deposits into savings (from transactions table)
    cursor.execute("""
        SELECT SUM(transaction_amount) FROM transactions
        WHERE transaction_type = 'deposit'
        AND account_code = 'SAV01'
        AND strftime('%Y', transaction_date) = ?
        AND strftime('%m', transaction_date) = ?
        AND is_primary = ?
    """, (current_year, current_month, primary))
    direct_deposits = cursor.fetchone()[0] or 0.0

    # 2. Transfers into savings (from double_entry table)
    cursor.execute("""
        SELECT SUM(transaction_amount) FROM transactions
        WHERE transaction_type = 'transfer'
        AND  account_code = 'SAV01'
        AND strftime('%Y', transaction_date) = ?
        AND strftime('%m', transaction_date) = ?
        AND is_primary = ?
    """, (current_year, current_month, primary))
    transfer_credits = cursor.fetchone()[0] or 0.0

    conn.close()

    # Total savings = deposits + transfers
    total_savings = direct_deposits + transfer_credits
    return total_savings

this = query_expense_groups()
print(this)