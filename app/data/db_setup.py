import sqlite3
# Connect to the database
conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\core\data\ledger.db')
cursor = conn.cursor()

#Create the table
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS transactions(
#     transaction_number INTEGER,
#     transaction_type TEXT,
#     transaction_date DATE,
#     transaction_amount REAL,
#     transaction_classifier TEXT,  
#     description TEXT,
#     account_code TEXT,
#     account_number INTEGER,
#     is_primary INTEGER,
#     PRIMARY KEY (transaction_number, transaction_classifier)
#     FOREIGN KEY (account_code) REFERENCES accounts(account_code),
#     FOREIGN KEY (account_number) REFERENCES accounts(account_number)

# )
# """)

#     # PRIMARY KEY (transaction_number, transaction_type),
#     # FOREIGN KEY (transaction_number, transaction_type)
#     #     REFERENCES transactions(transaction_number, transaction_type)
# conn.commit()
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS double_entry (
#     transaction_number INTEGER,
#     transaction_type TEXT,
#     transaction_date DATE,
#     transaction_amount REAL,
#     transaction_classifier TEXT,  
#     description TEXT,
#     account_code TEXT,
#     account_number INTEGER,
#     is_primary INTEGER,
#     PRIMARY KEY (transaction_number, transaction_classifier),
#     FOREIGN KEY (account_code) REFERENCES accounts(account_code),
#     FOREIGN KEY (account_number) REFERENCES accounts(account_number),
#     FOREIGN KEY (transaction_number)
#         REFERENCES transactions(transaction_number)
# )
# """)
# conn.commit()
# # cursor.execute('''UPDATE double_entry 
# #                SET transaction_amount = 1.05
# #                WHERE transaction_number = 4
# # #                   ''')

# # cursor.execute('''DELETE FROM double_entry
# # ''')
# # # cursor.execute("""
# # # ALTER TABLE transactions ADD COLUMN is_primary INTEGER """)
# # # conn.commit()
# conn.commit()

# # Commit the transaction
# cursor.execute("""
# CREATE INDEX idx_transaction_number ON transactions(transaction_number);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_transaction_date ON transactions(transaction_date);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_transaction_type ON transactions(transaction_type);""")

# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_transaction_amount ON transactions(transaction_amount);""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_transaction_classifier ON transactions(transaction_classifier);""")
# conn.commit()


# # cursor.execute("""
# # CREATE INDEX idx_transaction_number ON double_entry(transaction_number);""")
# # conn.commit()
# # cursor.execute("""
# # CREATE INDEX idx_transaction_date ON double_entry(transaction_date);""")
# # conn.commit()
# # cursor.execute("""
# # CREATE INDEX idx_transaction_type ON double_entry(transaction_type);""")

# # conn.commit()
# # cursor.execute("""
# # CREATE INDEX idx_transaction_amount ON double_entry(transaction_amount);""")
# # conn.commit()
# # cursor.execute("""
# # CREATE INDEX idx_transaction_classifier ON double_entry(transaction_classifier);""")
# # conn.commit()

# # conn.close()

# # # # # conn.close()

# # # # cursor.execute('DELETE FROM accounts')

# # # # # # # # Commit the transaction
# # # # conn.commit()
# # # # conn.close()
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS accounts(
#                account_number INTEGER PRIMARY KEY,
#                account_name TEXT UNIQUE,
#                account_code TEXT UNIQUE,
#                account_type TEXT,
#                account_balance REAL)""")
# conn.commit()
# # # # # conn.close()

# # # # # cursor.execute("PRAGMA index_list('transactions');")
# # # # # indexes = cursor.fetchall()
# # # # # print(indexes)
# # # # # conn.close()

# # # # # cursor.execute("PRAGMA table_info('accounts');")
# # # # # schema_info = cursor.fetchall()
# # # # # print(schema_info)

# # # # # cursor.execute("DROP INDEX idx_transaction_type;")
# # # # # conn.commit()

# cursor.execute("""
# CREATE INDEX idx_account_number ON accounts(account_number);""")
# conn.commit
# cursor.execute("""
# CREATE INDEX idx_account_name ON accounts(account_name);""")
# conn.commit
# cursor.execute("""
# CREATE INDEX idx_account_code ON accounts(account_code);""")
# conn.commit()
# # # # conn.close()


# # # # # # # # # 
# # # # # # # # cursor.execute('DELETE FROM accounts')
# # # # # cursor.execute('''
# # # # #     UPDATE accounts
# # # # #     SET account_balance = 572.00
# # # # #     WHERE account_number = 203
# # # # # ''')

# # # # # # cursor.execute( '''DELETE FROM transactions WHERE transaction_type LIKE '%credi%';''')
# # # # # # # # # # # Commit the transaction

# # # # # # conn.close()
# try:
#     data = [
#     (101, 'cash', 'CAS01', 'asset', 0.00),
#     (102, 'checking', 'CHK01', 'asset', 0.00),
#     (103, 'savings', 'SAV01', 'asset', 0.00),
#     (104, 'accounts_receivable', 'ACR01', 'asset', 0.00),
#     (105, 'supplies', 'SUP01', 'asset', 0.00),
#     (106, 'prepaid_insurance', 'PRI01', 'asset', 0.00),
#     (107, 'equipment_office', 'EQO01', 'asset', 0.00),
#     (108, 'accumulated_depreciation_office', 'ACO01', 'asset', 0.00),
#     (109, 'vehicle_asset', 'VEH01', 'asset', 0.00),
#     (110, 'accumulated_depreciation_vehicle', 'ACV01', 'asset', 0.00),
#     (111, 'business', 'BUS01', 'asset', 0.00),
#     (112, 'investments', 'INV01', 'asset', 0.00),
#     (113, 'health_savings_account', 'HSA01', 'asset', 0.00),
#     (114, 'retirement', 'RET01', 'asset', 0.00),
#     (115, 'education_savings_account', 'ESA01', 'asset', 0.00),
#     (116, 'cryptocurrency', 'CRY01', 'asset', 0.00),
#     (117, 'property', 'PRO01', 'asset', 0.00),
#     (118, 'propeerty_accumulated_depreciation', 'PDA01', 'asset', 0.00),
#     (201, 'credit_cards', 'CRC02', 'liability', 0.00),
#     (202, 'accounts_payable', 'ACP02', 'liability', 0.00),
#     (203, 'short_term_loans', 'STL02', 'liability', 0.00),
#     (204, 'long_term_loans', 'LTL02', 'liability', 0.00),
#     (205, 'unearned_fees', 'UNF02', 'liability', 0.00),
#     (301, 'common_stock', 'COS03', 'equity', 0.00),
#     (302, 'retained_earnings', 'REE03', 'equity', 0.00),
#     (303, 'net_income', 'NEI03', 'equity', 0.00),
#     (401, 'salary', 'SAL04', 'income', 0.00),
#     (402, 'other', 'OTH04', 'income', 0.00),
#     (403, 'tax_refund', 'TAX04', 'income', 0.00),
#     (404, 'investment_income', 'INV04', 'income', 0.00),
#     (501, 'rent', 'REN05', 'expense', 0.00),
#     (502, 'grocery', 'GRO05', 'expense', 0.00),
#     (503, 'internet', 'INT05', 'expense', 0.00),
#     (504, 'phone', 'PHO05', 'expense', 0.00),
#     (505, 'insurance', 'INS05', 'expense', 0.00),
#     (506, 'cable', 'CAB05', 'expense', 0.00),
#     (507, 'vehicle_expense', 'VEHX05', 'expense', 0.00),
#     (508, 'supplies_expense', 'SUPX05', 'expense', 0.00),
#     (509, 'depreciation_office', 'DEOX05', 'expense', 0.00),
#     (510, 'depreciation_vehicle', 'DEVX05', 'expense', 0.00),
#     (511, 'miscellaneous', 'MIS05', 'expense', 0.00),
#     (512, 'transportation', 'TRA05', 'expense', 0.00),
#     (513, 'healthcare', 'HEA05', 'expense', 0.00),
#     (514, 'entertainment', 'ENT05', 'expense', 0.00),
#     (515, 'dining_out', 'DIN05', 'expense', 0.00),
#     (516, 'travel', 'TRV05', 'expense', 0.00),
#     (517, 'education', 'EDU05', 'expense', 0.00),
#     (518, 'deprecisation_property', 'DEPX05', 'expense', 0.00),
#     (519, 'taxes_expense', 'TAX05', 'expense', 0.00),

# ]
#     cursor.executemany('''
#     INSERT INTO accounts (account_number, account_name, account_code, account_type, account_balance)
#     VALUES (?, ?, ?, ?, ?)
#     ''', data)

# # Commit the transaction
#     conn.commit()
# # #     print("Data inserted successfully.")
# # # except sqlite3.Error as e:
# # #     print(f"An error occurred: {e}")

# finally:
#    conn.close()
# # # cursor.execute("""
# # # CREATE TABLE IF NOT EXISTS assets(
# # #                 id INTEGER PRIMARY KEY,
# # #                 account_number INTEGER,
# # #                 cash REAL,
# # #                 checking REAL,
# # #                 savings REAL,
# # #                 accounts_receivable REAL,
# # #                 supplies REAL,
# # #                 prepaid_insurance REAL, 
# # #                 equipment_office REAL,
# # #                 accumulated_depreciation_office REAL,
# # #                 equipment_vehicle REAL,
# # #                 accumulated_depreciation_vehicle REAL,
# # #                 FOREIGN KEY (account_number) REFERENCES accounts(account_number))""")


# # # cursor.execute("""
# # # CREATE TABLE IF NOT EXISTS liabilities(
# # #                 id INTEGER PRIMARY KEY,
# # #                 account_number INTEGER,
# # #                 credit_cards REAL, 
# # #                 accounts_payable REAL, 
# # #                 short_term_loans REAL,
# # #                 long_term_loans REAL,
# # #                 unearned_fees REAL,
# # #                 FOREIGN KEY (account_number) REFERENCES accounts(account_number))""")


# # # cursor.execute(""" 
# # # CREATE TABLE IF NOT EXISTS equity(
# # #                 id INTEGER PRIMARY KEY,
# # #                 account_number INTEGER,
# # #                 common_stock REAL,
# # #                 retained_earnings REAL,
# # #                 net_income REAL,
# # #                 FOREIGN KEY (account_number) REFERENCES accounts(account_number))""")


# # # cursor.execute("""
# # # CREATE TABLE IF NOT EXISTS income(
# # #                 id INTEGER PRIMARY KEY,
# # #                 account_number INTEGER,
# # #                 salary REAL,
# # #                 other REAL,
# # #                 FOREIGN KEY (account_number) REFERENCES accounts(account_number))""")

# # # cursor.execute("""
# # # CREATE TABLE IF NOT EXISTS expenses(
# # #                 id INTEGER PRIMARY KEY,
# # #                 account_number INTEGER,
# # #                 rent REAL, 
# # #                 grocery REAL,
# # #                 internet REAL, 
# # #                 phone REAL,
# # #                 insurance REAL,
# # #                 cable REAL,
# # #                 vehicle REAL, 
# # #                 supplies REAL,
# # #                 depreciation_office,
# # #                 depreciation_vehicle REAL,
# # #                 miscellaneous REAL,
# # #                 FOREIGN KEY (account_number) REFERENCES accounts(account_number))""")

# # # cursor.execute("""
# # # CREATE TABLE IF NOT EXISTS IncomeStatement (
# # #     id INTEGER PRIMARY KEY,
# # #     revenue REAL,
# # #     expenses REAL,
# # #     net_income REAL
# # # )""")


# # # cursor.execute("""
# # # CREATE TABLE IF NOT EXISTS StockholdersEquity (
# # #     id INTEGER PRIMARY KEY,
# # #     common_stock REAL,
# # #     retained_earnings REAL,
# # #     total_equity REAL
# # # )""")


# # # cursor.execute("""
# # # CREATE TABLE IF NOT EXISTS FinancialStatement (
# # #     id INTEGER PRIMARY KEY,
# # #     balance_sheet_id INTEGER,
# # #     income_statement_id INTEGER,
# # #     stockholders_equity_id INTEGER,
# # #     FOREIGN KEY (balance_sheet_id) REFERENCES BalanceSheet(id),
# # #     FOREIGN KEY (income_statement_id) REFERENCES IncomeStatement(id),
# # #     FOREIGN KEY (stockholders_equity_id) REFERENCES StockholdersEquity(id)
# # # )""")


# # # # # Try to insert a record with an invalid TransactionType
# # # # try:
# # # #     cursor.execute('''
# # # #     INSERT INTO Transactions (TransactionNumber, Balance, Date, Amount, TransactionType)
# # # #     VALUES (1, 1000.00, '2025-02-16', 100.00, 'blue')
# # # #     ''')
# # # #     conn.commit()
# # # # except sqlite3.IntegrityError as e:
# # # #     print(f"Error: {e}")

# # # # # Close the connection
# # # # conn.close()

# # # # CHECK(transaction_type IN ('Credit', 'Debit'))




# # # cursor.execute("PRAGMA index_list('transactions')")
# # # indexes = cursor.fetchall()

# # # Print the results
# # # for index in indexes:
# # #     print(index)
# try:
#     data = [
#         (1, 'cash_received', '2023-10-01', 500.00, 'debit', 'Initial deposit', 'CAS01', 101, 1),
#         (2, 'deposit', '2023-10-05', 500.00, 'debit', 'Paycheck deposit', 'CHK01', 102, 1),
#         (3, 'purchase', '2023-10-10', 200.00, 'credit', 'Grocery shopping', 'GRO05', 502, 1),
#     ]

#     cursor.executemany('''  
#     INSERT INTO transactions (transaction_number, transaction_type, transaction_date, transaction_amount, transaction_classifier, description, account_code, account_number, is_primary)        
#     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''', data)
# # # # # Commit the transaction
#     conn.commit()           
# finally:
 #   conn.close()

#     """Initialize the SQLite database to store user credentials."""
#     conn = sqlite3.connect(DB_FILE)
#     cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_info (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL
    )
""")
conn.commit()
conn.close()