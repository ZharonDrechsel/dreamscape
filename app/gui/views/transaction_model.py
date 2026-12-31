#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0

""" A table model for transaction display and transaction management"""


#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PySide6.QtWidgets import QLabel
from PySide6.QtGui import QColor, QFont
from PySide6.QtCore import QAbstractTableModel, QModelIndex, Qt
from datetime import datetime

class TransactionModel(QAbstractTableModel):
    def __init__(self, transactions, parent=None):
        super().__init__(parent)
        # self.transactions = transactions
        self.rows = transactions


        self.headers = ['transaction_date', 'transaction_type', 'description', 'transaction_amount']

    # def rowCount(self, parent=QModelIndex()):
    #     return len(self.transactions)
    def rowCount(self, parent=QModelIndex()):
        return len(self.rows)

    def columnCount(self, parent=QModelIndex()):
        return len(self.headers)



    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None

        row = self.rows[index.row()]


        if row["type"] == "header":
            if role == Qt.DisplayRole:
                if index.column() == 0:
                    date = datetime.strptime(row['date'], '%Y-%m-%d')
                    new_date = datetime.strftime(date, "%B %d, %Y")
                    return new_date
                return ""
            if role == Qt.TextAlignmentRole:
                return Qt.AlignCenter
            # if role == Qt.BackgroundRole: 
            #     return QColor("#4682b4")
            if role == Qt.ForegroundRole:
                return QColor("#b8cfe0")
            if role == Qt.FontRole: 
                font = QFont()
                font.setPointSize(20) # bigger for headers font.setBold(True)
                return font
            return None

        # Transaction row
        txn = row["txn"]
        col = index.column()

        if role == Qt.DisplayRole:
            if col == 0:
                return txn.transaction_type
            elif col == 1:
                return txn.description
            elif col == 2:
                return f"$ {txn.transaction_amount:.2f}"

        if role == Qt.TextAlignmentRole and col == 2:
            return Qt.AlignRight | Qt.AlignVCenter
 
        if role == Qt.TextAlignmentRole and col == 1:
            return Qt.AlignLeft | Qt.AlignVCenter
        # if role == Qt.BackgroundRole:
        #     return QColor("#0f0f0f")
        if role == Qt.ForegroundRole:
            if col == 0:
                return QColor("#b8cfe0")
            if col == 1:
                return QColor('#b8cfe0')
            if col == 2:
                return QColor("#FFD700")
        
        
        return None

    # def headerData(self, index, section, orientation, role=Qt.DisplayRole):            
    #         if role == Qt.TextAlignmentRole:
    #             col = index.column()
    #         # Example: Align column 0 left, column 1 center, column 2 right
    #             if col == 3:
    #                 return Qt.AlignRight | Qt.AlignCenter
                

    #             # Set background color for horizontal headers
    #         if role == Qt.BackgroundRole and orientation == Qt.Horizontal:
    #             colors = [QColor("#ffcccc"), QColor("#ccffcc"), QColor("#ccccff")]
    #             return colors[section % len(colors)]

    #         # Optional: set text color
    #         if role == Qt.ForegroundRole and orientation == Qt.Horizontal:
    #             return QColor("black")

    #         return None



    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role == Qt.DisplayRole and orientation == Qt.Horizontal:
            return self.headers[section]
        if role == Qt.BackgroundRole and orientation == Qt.Horizontal:
            colors = [QColor("#f30808")]
            return colors[section% len(colors)] 
        if role == Qt.ForegroundRole and orientation == Qt.Horizontal:
            return QColor("black")
        
        return None

    def flags(self, index):
        row = self.rows[index.row()]
        if row["type"] == "header":
            return Qt.ItemIsEnabled  # not selectable
        return super().flags(index)


# from PySide6.QtWidgets import QApplication, QTableView
# import sys
# transactions = [
#     ["2025-11-17", "Deposit", "Paycheck", "Checking", 2000.00],
#     ["2025-11-16", "Withdrawal", "Groceries", "Checking", -150.25],
# ]

# app = QApplication(sys.argv)
# view = QTableView()
# model = TransactionModel(transactions)
# view.setModel(model)
# view.show()
# app.exec()
