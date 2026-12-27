import sqlite3
# Connect to the database
conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\budget.db')
cursor = conn.cursor()



cursor.execute('''DELETE FROM bil''')
conn.commit()
conn.close()

# cursor.execute(''' DELETE from income_source next_occurrence where income_id = 1''')
# cursor.execute('''UPDATE bills SET initial_date = due_date''')
# conn.commit()
# # cursor.execute('''ALTER TABLE bills ADD COLUMN initial_date DATE''')

# conn.commit()
# conn.close()
# cursor.execute("PRAGMA table_info(bills)")
# columns = cursor.fetchall()


# for col in columns:
  
#     print(f" - {col[1]}: {col[2]}")
# conn.commit()


# conn.close()
# cursor.execute('''ALTER TABLE income_source ADD COLUMN source_creation DATE;''')
# conn.commit()
# cursor.execute(''' UPDATE income_source set source_creation = "2026-05-23" where income_id = 1;''')

# conn.commit() 
# cursor.execute(''' UPDATE income_source set source_creation = "2026-06-01" where income_id = 2;''')
# conn.commit()
# cursor.execute(''' UPDATE income_source set next_occurrence = "2026-06-01" where income_id = 2;''')
# conn.commit()
# cursor.execute(''' UPDATE income_source set first_occurrence = "2026-06-01" where income_id = 2;''')
# conn.commit()
# conn.close()

# cursor.execute("UPDATE transactions SET transaction_date = '2026-03-05' " \
# "WHERE transaction_number = 53")
# conn.commit()
# conn.close()
# data = cursor.fetchall()
# for row in data:
#     print(row)
# # Create the table
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS transactions(
#     transaction_number INTEGER,
#     transaction_type TEXT,
#     transaction_date DATE,
#     transaction_amount REAL,
#     transaction_classifier TEXT,  
#     description TEXT,
#     account_code TEXT,
#     is_primary INTEGER,
#     PRIMARY KEY (transaction_number, transaction_classifier),
#     FOREIGN KEY (account_code) REFERENCES accounts(account_code)
# );""")
# conn.commit()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS domain_registery(
#     id INTEGER PRIMARY KEY,
#     name TEXT UNIQUE,
#     alias TEXT UNIQUE,
#     role TEXT,
#     access_code TEXT,
#     access_key INTEGER,
#     FOREIGN KEY(access_key) references domain_registery(id)

# );""")
# conn.commit()
# conn.close()
# # # # conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\ledger.db')
# # # # cursor = conn.cursor()
# cursor.execute(""" CREATE TABLE IF NOT EXISTS income_source(
#     income_id INTEGER PRIMARY KEY,
#     source TEXT,
#     classification TEXT NOT NULL,
#     net_amount REAL NOT NULL,
#     gross_amount REAL NOT NULL,
#     tax_amount REAL NOT NULL,
#     recurrence TEXT NOT NULL,
#     payment_method TEXT NOT NULL, 
#     routing TEXT NOT NULL,
#     is_recurring INTEGER NOT NULL DEFAULT 0,
#     status TEXT NOT NULL DEFAULT 'PAID',
#     next_occurrence DATE,
#     auto_deposit INTEGER NOT NULL DEFAULT 0,
#     recurrence_interval INTEGER

#                );""")
# # # # # cursor.execute('''UPDATE double_entry 
# # # # #                SET transaction_amount = 1.05
# # # # #                WHERE transaction_number = 4
# # # # #                   ''')
# conn.commit()
# # # # conn.close()
# # # # conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\ledger.db')
# # # # cursor = conn.cursor()


# cursor.execute("""CREATE TABLE IF NOT EXISTS bills(
#                identifier INTEGER PRIMARY KEY,
#                name TEXT UNIQUE,
#                payment_method TEXT,
#                payment REAL NOT NULL DEFAULT 0.00,
#                due_date DATE,
#                expense_type TEXT,
#                is_recurring INTEGER NOT NULL DEFAULT 0,
#                status TEXT NOT NULL,
#                routing TEXT,
#                auto_pay INTEGER NOT NULL DEFAULT 0,
#                recurrence TEXT,
#                tag TEXT,
#                recurrence_interval INTEGER,
#                grouping TEXT
#                )""")

# conn.commit()
# cursor.execute("ALTER TABLE bills RENAME column groupint TO grouping;")
# # cursor.execute("CREATE INDEX IF NOT EXISTS idx_due_date ON bills(due_date); ")
# conn.commit()
# cursor.execute("CREATE INDEX IF NOT EXISTS idx_name ON bills(name); ")
# conn.commit()
# cursor.execute("CREATE INDEX IF NOT EXISTS idx_is_recurring ON bills(is_recurring); ")
# conn.commit()
# cursor.execute("CREATE INDEX IF NOT EXISTS idx_bills_routing ON bills(routing); ")
# conn.commit()
# cursor.execute("CREATE INDEX IF NOT EXISTS idx_bill_status ON bills(status); ")
# conn.commit()
# cursor.execute("CREATE INDEX IF NOT EXISTS idx_next_occurrence ON bills(next_occurrence); ")
# conn.commit()
# cursor.execute("CREATE INDEX IF NOT EXISTS idx_expense_type ON bills(expense_type); ")
# conn.commit()
# cursor.execute("CREATE INDEX IF NOT EXISTS idx_payment_method ON bills(payment_method); ")
# conn.commit()
# cursor.execute("CREATE INDEX IF NOT EXISTS idx_grouping ON bills(grouping); ")
# conn.commit()
# try:
#     data =[ (1, 'internet', 'debit', 67, '2026-03-11', 'fixed', 1, 'unpaid', 'checking', 1,'monthly', 'Null', 0, 'direct'),			
#             (2, 'phone', 'debit', 115, '2026-03-17', 'fixed', 1, 'unpaid', 'checking', 1,'monthly', 'Null', 0, 'direct'),			
#             (3,	'cable'	, 'debit', 16.98, '2026-03-20','fixed', 1, 'unpaid', 'checking', 1, 'monthly', 'Null', 0, 'direct'),			
#             (4,	'rent', 'venmo', 640, '2026-03-24', 'fixed', 1, 'unpaid',  'checking' , 1,	'monthly', 'Null', 0, 'direct')	]
#     cursor.executemany('''INSERT INTO bills (identifier, name, payment_method, payment, due_date, expense_type, is_recurring, status, routing, auto_pay, recurrence, tag, recurrence_interval, grouping)
#                           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''', data)
# except sqlite3.IntegrityError as e:
#     print(f"An integrity error occurred: {e}")
# except sqlite3.Error as e:
#     print(f"An error occurred: {e}")
# cursor.execute("ALTER TABLE bills ADD COLUMN initial_due_date DATE;")
# # finally:
# conn.commit()
# cursor.execute("UPDATE bills SET initial_due_date = due_date;")
# conn.commit()
# conn.close()

# # # cursor.execute('''DELETE FROM expenses
# # # ''')
# cursor.execute("""
# ALTER TABLE income_source ADD COLUMN first_occurrence DATE; """)
# conn.commit()
# conn.close()

# # # conn.close()
# cursor.execute("""
# CREATE INDEX idx_due_date ON bills(due_date);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_source ON income_source(source);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_name ON bills(name);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_is_recurring ON income_source(is_recurring);""")
# conn.commit()
# # cursor.execute("""
# # CREATE INDEX idx_is_recurring ON expenses(is_recurring);""")
# # conn.commit()
# # cursor.execute("""
# # CREATE INDEX idx_is_recurring ON expenses(is_recurring);""")
# # conn.commit()
# cursor.execute("""
# CREATE INDEX idx_income_routing ON income_source(routing);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_bills_routing ON bills(routing);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_classification ON income_source(classification);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_income_status ON income_source(status);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_bill_status ON bills(status);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_next_occurrence ON income_source(next_occurrence);""")
# conn.commit()

# # # # # # # Commit the transaction
# cursor.execute("""
# CREATE INDEX idx_transaction_number ON transactions(transaction_number);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_transaction_date ON transactions(transaction_date);""")
# conn.commit()
# # # # # cursor.execute("""
# # # # # # # CREATE INDEX idx_bill_name ON fixed_expenses(bill_name);""")
# # # # # # # # Commit the transaction
# # # # # # cursor.execute("""
# # # # # # CREATE INDEX idx_due_date ON fixed_expenses(due_date);""")
# # # # # # conn.commit()
# # # # # # cursor.execute("""
# # # # # # CREATE INDEX idx_status ON fixed_expenses(status);""")
# # # # # # conn.commit()
# # # # # # cursor.execute("""
# # # # # # CREATE INDEX idx_grouping ON fixed_expenses(grouping);""")


# # # cursor.execute("""
# # CREATE INDEX idx_transaction_amount ON transactions(transaction_amount);""")
# # conn.commit()
# # cursor.execute("""
# # CREATE INDEX idx_transaction_classifier ON transactions(transaction_classifier);""")
# # conn.commit()



# # # # # # # # # cursor.execute('DELETE FROM accounts')

# # # # # # # # # # # # # Commit the transaction
# # # # # # # # # conn.commit()
# # # # # # # # # conn.close()
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS accounts(
#                account_number INTEGER PRIMARY KEY,
#                account_name TEXT UNIQUE,
#                account_code TEXT UNIQUE,
#                account_type TEXT,
#                account_balance REAL,
#                display_name TEXT UNIQUE,
#                classification TEXT )""")
# conn.commit()
# # # # # # # # # conn.close()

# # # # # # # # # # cursor.execute("PRAGMA index_list('transactions');")
# # # # # # # # # # indexes = cursor.fetchall()
# # # # # # # # # # print(indexes)
# # # # # # # # # # conn.close()

# # # # # # # # # # cursor.execute("PRAGMA table_info('accounts');")
# # # # # # # # # # schema_info = cursor.fetchall()
# # # # # # # # # # print(schema_info)

# # # # # # # # # # cursor.execute("DROP INDEX idx_transaction_type;")
# # # # # # # # # # conn.commit()

# cursor.execute("""
# CREATE INDEX idx_account_number ON accounts(account_number);""")
# conn.commit
# cursor.execute("""
# CREATE INDEX idx_account_name ON accounts(account_name);""")
# conn.commit
# cursor.execute("""
# CREATE INDEX idx_account_code ON accounts(account_code);""")
# conn.commit()
# # # # # # # # conn.close()


# # # # # # # # # # # # # # 
# # # # # # # # # # # # # cursor.execute('DELETE FROM accounts')
# # # cursor.execute('''
# # #     UPDATE expenses
# # #     SET identifier = 1001
# # #     WHERE identifier = 0
# # # ''')
# # # conn.commit()
# # # conn.close()
# # # # # # # # # # # cursor.execute( '''DELETE FROM transactions WHERE transaction_type LIKE '%credi%';''')
# # # # # # # # # # # # # # # # Commit the transaction

# # # # # # # # # # # conn.close()
# try:
#     data = [
#     (1, 'system', 'sys', 'administration', 'sys::high::system', None),
#     (2, 'user', 'user', 'interacion', "user::med::user", None),
#     (3, 'accounting', 'acc', 'operations', "acc::med::ledger", None),
#     (4, 'budgeting', 'budg', 'operations', "budg::med::budget", None),
#     (5, 'analytics', 'data', 'operations', "data::med::ledger", None),
#     (6, 'planning', 'plan', 'information', "plan::low::budget", None),
#     (7, 'accounts', 'acn', 'deposition', "acn::low::ledger", 3),
#     (8, 'transactions', 'txn', 'deposition', "txn::low::ledger", 3),
#     (9, 'income', 'inc', 'deposition', 'inc::low::ledger', 3),
#     (10, 'expenses', 'exp', 'anticiapation', 'exp::low::ledger', 3),
#     (11, 'spending_category', 'cat', 'evaluation', 'cat::low::budget', 4),
#     (12, 'allocations', 'alc', 'evalutation', 'cat::low::budget', 4)
#     ]
    
# #     (106, 'supplies', 'SUP01', 'asset', 0.00, 'Supplies', 'business'),
# #     (107, 'accounts_receivable', 'ACR01', 'asset', 0.00, 'Accounts Receivable', 'business'),
# #     (108, 'prepaid_insurance', 'PRI01', 'asset', 0.00, 'Prepaid Insurance', 'dual'),
# #     (109, 'prepaid_rent', 'PRR01', 'asset', 0.00, 'Prepaid Rent', 'business'),
# #     (110, 'electronics', 'ELE01', 'asset', 0.00, 'Electronics', 'business'),
# #     (111, 'vehicle', 'VEH01', 'asset', 0.00, 'Vehicle', 'dual'),
# #     (112, 'equipment_office', 'EQO01', 'asset', 0.00, 'Office Equipment', 'business'),
# #     (113, 'property', 'PRO01', 'asset', 0.00, 'Property', 'business'),
# #     (114, 'equipment_production', 'EQP01', 'asset', 0.00, 'Production Equipment', 'business'),

# #     (115, 'accumulated_depreciation_electronics', 'ACE01', 'asset', 0.00, 'Electronics Acc. Dep.', 'business'),
# #     (116, 'accumulated_depreciation_vehicle', 'ACV01', 'asset', 0.00, 'Vehicl Acc. Dep.', 'business'),
# #     (117, 'accumulated_depreciation_equipment_office', 'ACO01', 'asset', 0.00, 'Office Equip. Acc Dep', 'business'),
# #     (118, 'accumulated_depreciation_equipment_production', 'ACEP01', 'asset', 0.00, 'Production Equip. Acc. Dep.', 'business'),
# #     (119, 'accumulated_depreciation_property', 'ACP01', 'asset', 0.00, 'Property Acc. Dep.', 'business'),
# #     (120, 'operations', 'OPR01', 'asset', 0.00, 'Operations', 'business'),
# #     (201, 'credit_cards', 'CRC02', 'liability', 0.00, 'Credit Cards', 'dual'),
# #     (202, 'accounts_payable', 'ACP02', 'liability', 0.00, 'Accounts Payable', 'business'),
# #     (203, 'short_term_loans', 'STL02', 'liability', 0.00, 'Short-Term Loans', 'dual'),
# #     (204, 'long_term_loans', 'LTL02', 'liability', 0.00, 'Long-Term Loans', 'dual'),
# #     (205, 'unearned_fees', 'UNF02', 'liability', 0.00, 'Unearned Fees', 'business'),
# #     (206, 'taxes_payable', 'TAP02', 'liability', 0.00, 'Tax Payable', 'business'),
# #     (207, 'wages_payable', 'WAP02', 'liability', 0.00, 'Wage Payable', 'business'),

# #     (301, 'common_stock', 'COS03', 'equity', 0.00, 'Common Stock', 'business'),
# #     (302, 'retained_earnings', 'REE03', 'equity', 0.00, 'Retained Earnings', 'dual'),
# #     (303, 'net_income', 'NEI03', 'equity', 0.00, 'Net Income', 'dual'),
# #     (304, 'dividends', 'DIV03', 'equity', 0.00, 'Dividends', 'business'),
# #     (305, 'owners_draw', 'OWN03', 'equity', 0.00, 'Owners Draw', 'business'),

# #     (401, 'salary', 'SAL04', 'income', 0.00, 'Salary', 'personal'),
# #     (402, 'interest', 'INT04', 'income', 0.00, 'Interest', 'personal'),
# #     (403, 'sales_revenue', 'SAR04', 'income', 0.00, 'Sales Revenue', 'business'), 
# #     (404, 'rent_income', 'REI04', 'income', 0.00, 'Rent Income', 'business'),
# #     (405, 'capital_gains', 'CAP04', 'income', 0.00, 'Capital Gains', 'dual'),
# #     (406, 'tax_returns', 'TAI04', 'income', 0.00, 'Tax Income', 'business'),
# #     (407, 'commission_and_bonuses', 'COM', 'income', 0.00, 'Bonuses', 'dual'),
# #     (408, 'other', 'OTH04', 'income', 0.00, 'Other Income', 'dual'),
    

# #     (501, 'rent', 'REN05', 'expense', 0.00, 'Rent', 'dual'),
# #     (502, 'grocery', 'GRO05', 'expense', 0.00, 'Grocery', 'personal'),
# #     (503, 'internet', 'INT05', 'expense', 0.00, 'Internet', 'dual'),
# #     (504, 'phone', 'PHO05', 'expense', 0.00, 'Phone', 'dual'),
# #     (505, 'insurance', 'INS05', 'expense', 0.00, 'Insurance', 'dual'),
# #     (506, 'cable', 'CAB05', 'expense', 0.00, 'Cable', 'dual'),
# #     (507, 'utilities', 'UTI05', 'expense', 0.00, 'Utilities', 'dual'),
# #     (508, 'maintenance_and_repairs', 'MAR05', 'expense', 0.00, 'Maintenance', 'dual'),
# #     (509, 'transportation', 'TRA05', 'expense', 0.00, 'Transportation', 'dual'),
# #     (510, 'education', 'EDU05', 'expense', 0.00, 'Education', 'personal'),
# #     (511, 'medical', 'MED05', 'expense', 0.00, 'Medical', 'dual'),
# #     (512, 'entertainment', 'ENT05', 'expense', 0.00, 'Entertainment', 'dual'),
# #     (513, 'property_tax', 'PRT05', 'expense', 0.00, 'Property Tax', 'dual'),
# #     (514, 'vehicle_expense', 'VEX05', 'expense', 0.00, 'Vehicle Expense', 'dual'),
# #     (515, 'supplies_expense', 'SUX05', 'expense', 0.00, 'Supplies Expense', 'business'),
# #     (516, 'office_equipment_expense', 'OEX05', 'expense', 0.00, 'Office Expense', 'business'),
# #     (517, 'production_equipment_expense', 'PEX05', 'expense', 0.00, 'Production Equip Expense', 'business'),
# #     (518, 'electronics_expense', 'ELX05', 'expense', 0.00, 'Electronics Expense', 'business'),
# #     (519, 'property_expense', 'PRX05', 'expense', 0.00, 'Property Expense', 'dual'),
# #     (520, 'miscellaneous', 'MIS05', 'expense', 0.00, 'Miscellaneous Expense', 'dual'),
# #     (521, 'depreciation_property', 'DPR05', 'expense', 0.00, 'Property Depreciation', 'business'),
# #     (522, 'depreciation_office_equipment', 'DOX05', 'expense', 0.00, 'Office Equip. Depreciation', 'business'),
# #     (523, 'depreciation_vehicle', 'DVX05', 'expense', 0.00, 'Vehicle Depreciation', 'business'), 
# #     (524, 'depreciation_electronics', 'DEX05', 'expense', 0.00, 'Electronics Depreciation', 'business'),
# #     (525, 'depreciation_production_equipment', 'DPX05', 'expense', 0.00, 'Production Equip Depreciation', 'business'),
# #     (526, 'cost_of_goods_sold', 'COG05', 'expense', 0.00, 'COG', 'business'),
# #     (527, 'payroll_tax', 'PAT05', 'expense', 0.00, 'Payroll Tax', 'business'), 
# #     (528, 'wages', 'WAG05', 'expense', 0.00, 'Wages', 'business'),
# #     (529, 'advertising_and_marketing', 'ADV05', 'expense', 0.00, 'Marketing', 'business'),
# #     (530, 'dining', 'DIN05', 'expense', 0.00, 'Dining', 'dual'),
# #     (531, 'travel', 'TRV05', 'expense', 0.00, 'Travel', 'dual'), 
# #     (532, 'bank_fees', 'FEE05', 'expense', 0.00, 'Bank Fees', 'dual'),
# #     (533, 'professional_fees', 'PRO05', 'expense', 0.00, 'Professional Fees', 'business')
# # ]
    # cursor.executemany('''
    # INSERT INTO domain_registery (id, name, alias, role,  access_code, access_key)
    # VALUES (?, ?, ?, ?, ?, ?)
    # ''', data)

# # Commit the transaction
    # conn.commit()

# # CREATE INDEX idx_due_date ON bills(due_date);""")
# # conn.commit()
#     cursor.execute("""
#     CREATE INDEX idx_name ON domain_registery(name);""")
#     conn.commit()
#     cursor.execute("""
#     CREATE INDEX idx_alias ON domain_registery(alias);""")
#     conn.commit()
#     cursor.execute("""
#     CREATE INDEX idx_role ON domain_registery(role);""")
#     conn.commit()
#     cursor.execute("""
#     CREATE INDEX idx_access_code ON domain_registery(access_code);""")
#     conn.commit()
# # # # # # # #     print("Data inserted successfully.")
# except sqlite3.Error as e:
    # print(f"An error occurred: {e}")

# finally:
#    conn.close()
# # # # # # # cursor.execute("""
# # # # # # # CREATE TABLE IF NOT EXISTS assets(
# # # # # # #                 id INTEGER PRIMARY KEY,
# # # # # # #                 account_number INTEGER,
# # # # # # #                 cash REAL,
# # # # # # #                 checking REAL,
# # # # # # #                 savings REAL,
# # # # # # #                 accounts_receivable REAL,
# # # # # # #                 supplies REAL,
# # # # # # #                 prepaid_insurance REAL, 
# # # # # # #                 equipment_office REAL,
# # # # # # #                 accumulated_depreciation_office REAL,
# # # # # # #                 equipment_vehicle REAL,
# # # # # # #                 accumulated_depreciation_vehicle REAL,
# # # # # # #                 FOREIGN KEY (account_number) REFERENCES accounts(account_number))""")


# # # # # # # cursor.execute("""
# # # # # # # CREATE TABLE IF NOT EXISTS liabilities(
# # # # # # #                 id INTEGER PRIMARY KEY,
# # # # # # #                 account_number INTEGER,
# # # # # # #                 credit_cards REAL, 
# # # # # # #                 accounts_payable REAL, 
# # # # # # #                 short_term_loans REAL,
# # # # # # #                 long_term_loans REAL,
# # # # # # #                 unearned_fees REAL,
# # # # # # #                 FOREIGN KEY (account_number) REFERENCES accounts(account_number))""")


# # # # # # # cursor.execute(""" 
# # # # # # # CREATE TABLE IF NOT EXISTS equity(
# # # # # # #                 id INTEGER PRIMARY KEY,
# # # # # # #                 account_number INTEGER,
# # # # # # #                 common_stock REAL,
# # # # # # #                 retained_earnings REAL,
# # # # # # #                 net_income REAL,
# # # # # # #                 FOREIGN KEY (account_number) REFERENCES accounts(account_number))""")


# # # # # # # cursor.execute("""
# # # # # # # CREATE TABLE IF NOT EXISTS income(
# # # # # # #                 id INTEGER PRIMARY KEY,
# # # # # # #                 account_number INTEGER,
# # # # # # #                 salary REAL,
# # # # # # #                 other REAL,
# # # # # # #                 FOREIGN KEY (account_number) REFERENCES accounts(account_number))""")

# # # # # # # cursor.execute("""
# # # # # # # CREATE TABLE IF NOT EXISTS expenses(
# # # # # # #                 id INTEGER PRIMARY KEY,
# # # # # # #                 account_number INTEGER,
# # # # # # #                 rent REAL, 
# # # # # # #                 grocery REAL,
# # # # # # #                 internet REAL, 
# # # # # # #                 phone REAL,
# # # # # # #                 insurance REAL,
# # # # # # #                 cable REAL,
# # # # # # #                 vehicle REAL, 
# # # # # # #                 supplies REAL,
# # # # # # #                 depreciation_office,
# # # # # # #                 depreciation_vehicle REAL,
# # # # # # #                 miscellaneous REAL,
# # # # # # #                 FOREIGN KEY (account_number) REFERENCES accounts(account_number))""")

# # # # # # # cursor.execute("""
# # # # # # # CREATE TABLE IF NOT EXISTS IncomeStatement (
# # # # # # #     id INTEGER PRIMARY KEY,
# # # # # # #     revenue REAL,
# # # # # # #     expenses REAL,
# # # # # # #     net_income REAL
# # # # # # # )""")


# # # # # # # cursor.execute("""
# # # # # # # CREATE TABLE IF NOT EXISTS StockholdersEquity (
# # # # # # #     id INTEGER PRIMARY KEY,
# # # # # # #     common_stock REAL,
# # # # # # #     retained_earnings REAL,
# # # # # # #     total_equity REAL
# # # # # # # )""")


# # # # # # # cursor.execute("""
# # # # # # # CREATE TABLE IF NOT EXISTS FinancialStatement (
# # # # # # #     id INTEGER PRIMARY KEY,
# # # # # # #     balance_sheet_id INTEGER,
# # # # # # #     income_statement_id INTEGER,
# # # # # # #     stockholders_equity_id INTEGER,
# # # # # # #     FOREIGN KEY (balance_sheet_id) REFERENCES BalanceSheet(id),
# # # # # # #     FOREIGN KEY (income_statement_id) REFERENCES IncomeStatement(id),
# # # # # # #     FOREIGN KEY (stockholders_equity_id) REFERENCES StockholdersEquity(id)
# # # # # # # )""")


# # # # # # # # # Try to insert a record with an invalid TransactionType
# # # # # # # # try:
# # # # # # # #     cursor.execute('''
# # # # # # # #     INSERT INTO Transactions (TransactionNumber, Balance, Date, Amount, TransactionType)
# # # # # # # #     VALUES (1, 1000.00, '2025-02-16', 100.00, 'blue')
# # # # # # # #     ''')
# # # # # # # #     conn.commit()
# # # # # # # # except sqlite3.IntegrityError as e:
# # # # # # # #     print(f"Error: {e}")

# # # # # # # # # Close the connection
# # # # # # # # conn.close()

# # # # # # # # CHECK(transaction_type IN ('Credit', 'Debit'))




# # # # # # # cursor.execute("PRAGMA index_list('transactions')")
# # # # # # # indexes = cursor.fetchall()

# # # # # # # Print the results
# # # # # # # for index in indexes:
# # # # # # #     print(index)



# # # # cursor.execute("ALTER TABLE double_entry RENAME TO transactions;")
# # # # cursor.execute("PRAGMA table_info(double_entry);") 
# # # # print(cursor.fetchall())

# 2	internet		67			fixed	1	unpaid		1	monthly			
# 1	phone		115			fixed	1	unpaid		0	monthly			
# 4	cable		16.98			fixed	1	unpaid		1	monthly			
# 3	rent		640			fixed	1	unpaid	rent	1	monthly			
