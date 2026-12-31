#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from PySide6.QtWidgets import (
    QVBoxLayout, QHBoxLayout, QStackedLayout, QFormLayout,
    QWidget, QTableView, QFrame, QLabel, QPushButton, QTextEdit, QLineEdit,
    QSizePolicy, QHeaderView,  QApplication, QGraphicsOpacityEffect, QGridLayout
)


from ..gui.views.expenseview import FixedExpenseView


""" 
The Reminders class widget porovides a dedicated area for bill reminders and other notes of importance.
Contents are oblicated instances for fixed expenses and other informaltion like income.
"""


class Reminders(QWidget):
        def __init__(self, data = None):
                super().__init__()

                reminders_layout = QVBoxLayout()
                self.main_layout = QVBoxLayout()
                self.bill_reminder_container = QWidget()  ## container for all account views
                self.h_layout = QHBoxLayout()
                self.v_layout = QVBoxLayout()


                self.categories = {'fixed': FixedExpenseView()}
                self.main_layout.addWidget(QLabel("Reminders"))
                self.setLayout(self.main_layout)
                # self.options_buttons = [QPushButton(key) for key in self.categories.keys()]
                self.make_sections()
                self.fill_categories()
                self.expense_stack.addWidget(self.categories['fixed'])
    
def overview(self):
        overview_layout = QVBoxLayout()
        overview_grid = QGridLayout()


        overview_layout.addLayout(overview_grid)