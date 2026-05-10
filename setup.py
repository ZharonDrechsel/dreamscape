#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.0


import sys
import os
from PySide6.QtWidgets import  QVBoxLayout, QWidget, QPushButton, QFrame
from PySide6.QtWidgets import  QHBoxLayout, QTextEdit, QLineEdit, QLabel
from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import  QSizePolicy, QGraphicsOpacityEffect
from PySide6.QtCore import  QRect, QEasingCurve, QParallelAnimationGroup
from PySide6.QtCore import QPropertyAnimation, Qt

from app.gui.account_balance_update_form import AccountBalanceUpdateForm
from app.gui.components.form import NewTransactionEntryRequest
from app.gui.components.form import FixedExpenseUpdateRequest


from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QStackedWidget, 
    QPushButton, QLabel, QFrame, QSpacerItem, QSizePolicy
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont 
from app.accounting import statements




class SetupWizard(QWidget):
    """
    Setup/Onboarding wizard for budget app.
    Uses stacked widget with progress indicator and Next/Back navigation.
    """
    setup_completed = Signal()  # Emitted when user finishes setup
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.current_step = 0
        self.total_steps = 5
        self.accounting_cache = {}
        self.preferences_cache = {}
        self.accounts = statements.load_accounts_db()
        self.account_update = AccountBalanceUpdateForm()
        
        
        self.init_ui()
        self.update_navigation()

        for (classification, label), button in zip(self.account_update.account_types.items(), self.account_update.panel_buttons):
            button.clicked.connect(lambda _, c=classification: self.test_ui(c))
        print("printing panel buttons from the wizarnd init")
        print(self.account_update.panel_buttons)

        # self.account_update.update_accounts_button.clicked.connect(self.get_updates)

    def test_ui(self, c):
        self.account_update.show_account_update_fields(classification=c, accounts = self.accounts )
    def init_ui(self):
        """Initialize the wizard UI"""
        self.setStyleSheet("""
            QWidget {
                background-color: #0f0f0f;
                color: #D1D1D1;
            }
            QLabel {
                color: #D1D1D1;
            }
            QPushButton {
                background-color: transparent;
                color: #D1D1D1;
                border: none;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: 500;
            }
            QPushButton:hover {
                color: #4682B4;
            }
            QPushButton:disabled {
                color: #555555;
            }
        """)
        
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 30, 40, 30)
        main_layout.setSpacing(20)
        
        # Progress bar section
        self.progress_widget = self.create_progress_bar()
        main_layout.addWidget(self.progress_widget)
        
        # Stacked widget for pages
        self.stacked_widget = QStackedWidget()
        self.setup_pages = []
        
        # Create all setup pages
        self.create_pages()
        
        main_layout.addWidget(self.stacked_widget, 1)
        
        # Navigation buttons
        nav_layout = QHBoxLayout()
        nav_layout.setContentsMargins(0, 20, 0, 0)
        
        self.back_button = QPushButton("← Back")
        self.back_button.clicked.connect(self.go_back)
        
        nav_layout.addWidget(self.back_button)
        nav_layout.addStretch()
        
        self.next_button = QPushButton("Next →")
        self.next_button.clicked.connect(self.go_next)
        
        self.finish_button = QPushButton("Finish")
        self.finish_button.clicked.connect(self.finish_setup)
        self.finish_button.hide()
        
        nav_layout.addWidget(self.next_button)
        nav_layout.addWidget(self.finish_button)
        
        main_layout.addLayout(nav_layout)
        
    def create_progress_bar(self):
        """Create the progress indicator widget"""
        progress_widget = QWidget()
        progress_layout = QVBoxLayout(progress_widget)
        progress_layout.setContentsMargins(0, 0, 0, 20)
        progress_layout.setSpacing(10)
        
        # Step indicator labels
        step_layout = QHBoxLayout()
        self.step_labels = []
        
        step_names = [
            "Welcome",
            "Account Balance", 
            "Cash Flow",
            "Preferences",
            "Instructions"
        ]
        
        for i, name in enumerate(step_names):
            step_container = QVBoxLayout()
            step_container.setSpacing(5)
            
            # Circle indicator
            circle = QLabel(str(i + 1))
            circle.setAlignment(Qt.AlignCenter)
            circle.setFixedSize(30, 30)
            circle.setStyleSheet("""
                QLabel {
                    background-color: #2a2a2a;
                    border-radius: 15px;
                    color: #666666;
                    font-weight: bold;
                }
            """)
            
            # Step name
            label = QLabel(name)
            label.setAlignment(Qt.AlignCenter)
            label.setStyleSheet("font-size: 11px; color: #666666;")
            
            step_container.addWidget(circle, alignment=Qt.AlignCenter)
            step_container.addWidget(label)
            
            self.step_labels.append((circle, label))
            
            # Add to layout
            step_layout.addLayout(step_container)
            
            # Add connector line (except for last item)
            if i < len(step_names) - 1:
                line = QFrame()
                line.setFrameShape(QFrame.HLine)
                line.setStyleSheet("background-color: #2a2a2a; max-height: 2px;")
                line.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
                step_layout.addWidget(line, 1)
        
        progress_layout.addLayout(step_layout)
        
        return progress_widget
    
    def create_pages(self):
        """Create all setup pages"""
        # Page 1: Welcome
        welcome_page = self.create_welcome_page()
        self.add_page(welcome_page)
        
        # Page 2: Account Balance Entry
        # balance_page = AccountBalanceUpdateForm())
        self.add_page(self.account_update)
        
        # Page 3: Cash Flow (Income & Expenses)
        cashflow_page = FixedExpenseUpdateRequest(formatted=True)
        self.add_page(cashflow_page)
        
        # Page 4: Optional Preferences
        preferences_page = self.create_placeholder_page(
            "Preferences (Optional)",
            "Set your monthly savings goal and budget allocations, or skip this step."
        )
        self.add_page(preferences_page)
        
        # Page 5: Interface Instructions
        instructions_page = self.create_placeholder_page(
            "Getting Started",
            "Learn how to use the key features of your budget app."
        )
        self.add_page(instructions_page)
        
    def create_welcome_page(self):
        """Create the welcome/intro page"""
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(20)
        
        # Title
        title = QLabel("Welcome to Your Budget App")
        title.setStyleSheet("""
            color: #4682B4;
            font-size: 32px;
            font-weight: bold;
        """)
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Description
        description = QLabel(
            "Let's get you set up in just a few steps.\n\n"
            "We'll help you:\n"
            "• Set up your account balances\n"
            "• Enter your income and expenses\n"
            "• Configure your preferences\n"
            "• Learn the interface"
        )
        description.setStyleSheet("""
            color: #D1D1D1;
            font-size: 16px;
            line-height: 1.6;
        """)
        description.setAlignment(Qt.AlignCenter)
        description.setWordWrap(True)
        layout.addWidget(description)
        
        layout.addStretch()
        
        return page
    
    def create_placeholder_page(self, title, description):
        """
        Create a placeholder page with header.
        You'll add your custom form widgets to these pages.
        """
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)
        
        # Header
        header = QLabel(title)
        header.setStyleSheet("""
            color: #4682B4;
            font-size: 24px;
            font-weight: bold;
        """)
        layout.addWidget(header)
        
        # Description
        desc = QLabel(description)
        desc.setStyleSheet("color: #D1D1D1; font-size: 14px;")
        desc.setWordWrap(True)
        layout.addWidget(desc)
        
        # Separator line
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("background-color: #2a2a2a; max-height: 1px;")
        layout.addWidget(line)
        
        # Content area - THIS IS WHERE YOU ADD YOUR FORMS
        # Example:
        # form = AccountBalanceForm()
        # layout.addWidget(form)
        
        # Placeholder text (remove when adding actual forms)
        placeholder = QLabel("← Add your custom form widget here")
        placeholder.setStyleSheet("color: #666666; font-style: italic; padding: 40px;")
        placeholder.setAlignment(Qt.AlignCenter)
        layout.addWidget(placeholder, 1)
        
        return page
    
    def add_page(self, page):
        """Add a page to the wizard"""
        self.setup_pages.append(page)
        self.stacked_widget.addWidget(page)
        
    def go_next(self):
        """Navigate to next step"""
        if self.current_step < self.total_steps - 1:
            self.current_step += 1
            self.stacked_widget.setCurrentIndex(self.current_step)
            self.update_navigation()
            self.update_progress()
            
    def go_back(self):
        """Navigate to previous step"""
        if self.current_step > 0:
            self.current_step -= 1
            self.stacked_widget.setCurrentIndex(self.current_step)
            self.update_navigation()
            self.update_progress()
            
    def update_navigation(self):
        """Update button states based on current step"""
        # Back button
        self.back_button.setEnabled(self.current_step > 0)
        
        # Next/Finish buttons
        if self.current_step == self.total_steps - 1:
            self.next_button.hide()
            self.finish_button.show()
        else:
            self.next_button.show()
            self.finish_button.hide()
            
    def update_progress(self):
        """Update progress indicator to show current step"""
        for i, (circle, label) in enumerate(self.step_labels):
            if i < self.current_step:
                # Completed step
                circle.setStyleSheet("""
                    QLabel {
                        background-color: #4682B4;
                        border-radius: 15px;
                        color: #ffffff;
                        font-weight: bold;
                    }
                """)
                label.setStyleSheet("font-size: 11px; color: #4682B4;")
            elif i == self.current_step:
                # Current step
                circle.setStyleSheet("""
                    QLabel {
                        background-color: #4682B4;
                        border-radius: 15px;
                        color: #ffffff;
                        font-weight: bold;
                        border: 2px solid #6ba3d4;
                    }
                """)
                label.setStyleSheet("font-size: 11px; color: #D1D1D1; font-weight: bold;")
            else:
                # Upcoming step
                circle.setStyleSheet("""
                    QLabel {
                        background-color: #2a2a2a;
                        border-radius: 15px;
                        color: #666666;
                        font-weight: bold;
                    }
                """)
                label.setStyleSheet("font-size: 11px; color: #666666;")
                
    def finish_setup(self):
        """Called when user clicks Finish"""
        # Here you can save setup data, set flags, etc.
        self.setup_completed.emit()
        
    def get_page(self, index):
        """Get a specific page by index for adding custom widgets"""
        if 0 <= index < len(self.setup_pages):
            return self.setup_pages[index]
        return None


# Example usage
if __name__ == "__main__":
    from PySide6.QtWidgets import QApplication
    import sys
    
    app = QApplication(sys.argv)
    
    wizard = SetupWizard()
    wizard.setWindowTitle("Budget App Setup")
    wizard.resize(800, 600)
    wizard.show()
    
    # Example: Add your custom form to a page
    # balance_page = wizard.get_page(1)  # Account Balance page
    # balance_form = AccountBalanceForm()  # Your custom form
    # balance_page.layout().insertWidget(3, balance_form, 1)  # Insert after header/desc/line
    
    wizard.setup_completed.connect(lambda: print("Setup completed!"))
    
    sys.exit(app.exec())