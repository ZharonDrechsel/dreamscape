import sqlite3
from dataclasses import dataclass, field
# from typing import Dict, List
# # # Connect to the database
conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\app\accounting\user.db')
cursor = conn.cursor()
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS user_information(
#                id INTEGER PRIMARY KEY AUTOINCREMENT,
#                user_name TEXT,
#                password TEXT,
#                initialize_date TEXT,
#                last_open DATE,
#                onboarding_complete INTEGER
#                )
# """)
# cursor.execute("""
# ALTER TABLE user_information ADD COLUMN primary_account TEXT;
# """)
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS spending_category(
#     category_id INTEGER PRIMARY KEY,
#     category TEXT,
#     spending_limit REAL,
#     spending_total REAL,
#     frequency TEXT,
#     neccessity TEXT,
#     account_routing TEXT, 
#     creation_date TEXT,
#     parent_id INTEGER,
#     routing_id INTEGER,  
#     FOREIGN KEY (parent_id) REFERENCES spending_category(category_id)
# );""")

conn.commit()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS allocations(
#     allocation_id INTEGER PRIMARY KEY,
#     name TEXT,
#     spending_limit REAL, 
#     spending_total REAL,
#     frequency TEXT,
#     neccessity TEXT,
#     account_routing TEXT,
#     category_id INTEGER,
#     routing_id INTEGER,
#     FOREIGN KEY (category_id) REFERENCES spending_category(category_id)
# );""")
# conn.commit()
# cursor.execute("""
# CREATE INDEX idx_category ON spending_category(category);""")
# conn.commit()
# cursor.execute("""CREATE INDEX idx_name ON allocations(name);""")
# conn.commit()
# cursor.execute("""CREATE INDEX idx_account_routing ON allocations(account_routing);""")
# conn.commit()
# cursor.execute("""CREATE INDEX idx_account_routing ON spending_category(account_routing);""")
# conn.commit()
conn.close()

# class BudgetManager:
#     def __init__(self, data_stream):
#         self.data_stream = data_stream
#         self.in_process = False

#     def receive_message(self, message):
#         self._route_message(message)

@dataclass
class SpendingCategory:
    category_id: int
    category: str
    spending_limit: float
    spending_total: float
    account_routing: str
    frequency: str
    necessity: str
    creation_date: str
    parent_id: int 
    routing_id: int

@dataclass
class Allocation:
    allocation_id: int
    name: str
    spending_limit: float
    spending_total: float
    frequency: str
    necessity: str
    account_routing: str
    category_id: int
    routing_id: int
