#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright (c) 2020-2023, RTE (https://fivver.org)
# See AUTHORS.txt

# This file is the main entry point fo the application
# SignIn.py
import sys
from PySide6.QtWidgets import  QVBoxLayout, QWidget, QPushButton, QLabel, QLineEdit
from PySide6.QtWidgets import  QHBoxLayout, QFormLayout, QFrame, QSizePolicy
from PySide6.QtWidgets import QLabel
from PySide6.QtCore import QTimer, Qt

from PySide6.QtCore import Signal
from PySide6.QtGui import QFont
from .accounting.ledger import Ledger
from .ritualUI import RitualUI # type: ignore


class SignIn(QWidget):
    """
    The Log In module handles sign in procedures and logic. This module is seperated from the main 
    app for funcinoality purposes
    """

    login_valid  = Signal(bool)
    files = Signal(object)

    def __init__(self, system_records):
        super().__init__()
        
        layout = QVBoxLayout()
        self.analyst_layout = QVBoxLayout()
        self.info_frame = QFrame()
        self.analyst_panel = RitualUI()
        label = QLabel("Sign-In Page Loaded!")
        
        layout.addWidget(label)
        self.analyst_layout.addWidget(self.analyst_panel)
 
        self.text_editor = self.analyst_panel.interactive_editor


        # Create header frame and layout
        header_frame = QWidget()
        header_layout = QHBoxLayout()
        header_frame.setLayout(header_layout)
        #header_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        # Add label to header frame
        header = QLabel("Account Access")
        header.setStyleSheet("""
            QLabel {             
                            font-size: 32px;
                            font-weight : bold;
                            font-family : 'Lato';
                            color : #000000;}""")
        header_layout.addWidget(header)

        # Style the header frame
        header_frame.setStyleSheet("""
            background-color: #4682b4;
            border: 0px;
        """)

    
        # layout.addWidget(header_frame)
        vertical_center = QVBoxLayout()
        #
        vertical_center.addStretch()
    
        #header_layout.addStretch()
        header_frame.setFixedHeight(100)
        
        user_label = QLabel("Username")
        user_font = QFont('Arial', 18)
        user_label.setFont(user_font)
        user_label.setStyleSheet("""
        user_label {
        background-color: #0f0f0f;
        color: white;
        font-size: 18px;
        padding: 6px;
        font-family: 'Public Sans;
    }""")

        self.user_entry = QLineEdit()
        self.user_entry.returnPressed.connect(self.validate_user)
        self.user_entry.setFixedWidth(200)  # locks width to 200px
        self.user_entry.setFixedHeight(30)
#         self.user_entry.setStyleSheet("""
#     QLineEdit {
#         background-color: #0f0f0f;
#         color: white;
#         font-size: 18px;
#         padding: 6px;
#         font-family: 'Georgia';
#         border: none;
#     }
# """)
        self.user_entry.setStyleSheet("""
            QLineEdit {
                font-size: 28px;
                font-family: 'Public Sans';
                color: white;
                background-color: #0f0f0f;
                border: none;
            }
        """)


        pass_label = QLabel('Password')
        pass_font = QFont('Arial', 18)
        pass_label.setFont(pass_font)

        self.pass_entry = QLineEdit()
        self.pass_entry.setFixedHeight(30)
        self.pass_entry.setFixedWidth(200)

        submit = QPushButton("Sign In")
        submit.setFixedHeight(20)
        submit.setFixedWidth(100)
        submit.setStyleSheet("""
    QPushButton {
        background-color: #AA336A;
        color: white;
        font-size: 16px;
        font-family: 'Georgia';
        border: none;
        padding: 6px 12px;
    }
    QPushButton:hover {
        background-color: #CC4477;
    }
""")
        submit.clicked.connect(self.validate_user)
        center_widget = QWidget()
        log_in_layout = QFormLayout()
        row_layout = QHBoxLayout()
        #self.info_frame.setLayout(log_in_layout)
        log_in_layout.addRow(user_label, self.user_entry)
        log_in_layout.addRow(pass_label, self.pass_entry)
        log_in_layout.addRow(submit)
        center_widget.setLayout(log_in_layout)
        row_layout.addStretch()
        row_layout.addWidget(center_widget)
        row_layout.addStretch()

        

        vertical_center.addLayout(row_layout)

        
        # layout.addLayout(vertical_center)

        # layout.addLayout(self.analyst_layout)
        layout.setSpacing(20)
        log_in_layout.setContentsMargins(0, 30, 30, 30)
        
        
        layout.addWidget(header_frame)
        layout.addStretch()
        layout.addLayout(vertical_center)
        layout.addStretch()
        layout.addLayout(self.analyst_layout)
 
        self.setLayout(layout)
        #layout.addStretch()
        log_in_layout.setAlignment(Qt.AlignCenter | Qt.AlignCenter)  # Align right
        log_in_layout.setFormAlignment(Qt.AlignHCenter)


        self.intro_label = ("Welcom to the Hoirzon Financial Home by Dreamscape, introducing Ritual AI, your personal financial assistant. How can I help you today?"
        ""
        "This is a beta version 1.01. The AI compenent is not yet fully initialized. Instead,"
        "it will be recognized through a REGEX conditional function that takes apart sentence strcutrues in order to determine the base class of th sentence.Thes classes include:"
        "Exlamitive"
        "Interoaggative"
        "Imerative"
        "Declaritive"
        ""
        "Also, request is recognizd as an intent")
        # self.intro_label = QLabel("")  # Label to display the text
        #self.text_editor.setWordWrapMode(True)  # Enable word wrapping

        self.current_index = 0
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_text)

        self.start_typing()


    def start_typing(self):
        """Start the typewriter effect."""
        self.current_index = 0
        self.text_editor.setText("")  # Clear the label
        self.timer.start(30)  # Set the interval (50ms per character)


    def update_text(self):
        """Update the label with the next character."""
        if self.current_index < len(self.intro_label):
            self.text_editor.setText(self.intro_label[:self.current_index])

            #self.text_editor.setText(self.intro_label + self.intro_label[self.current_index])
            self.current_index += 1
        else:
            self.timer.stop()  # Stop the timer when the text is fully displayed

        self.text_editor.setStyleSheet("""
        QTextEdit {
            background-color: #0f0f0f;
            color: #e0e0e0;
            font-family: 'Lora';
            font-size: 24px;
            border: none;
            padding: 10px;
        }
    """)


    def validate_user(self):
        input = self.analyst_panel.submit_entry()
        user = self.user_entry.text()
        password = self.pass_entry.text()
        username = ['Zharon']
        password = ['ellie']
        # if user not in username:
        #     self.validation.emit(False)
        # else:
        #    #self.controller.show_frame("FileManager")  # opens the file manager page
        #     self.validation.emit(True)
        if user in username:
            self.login_valid.emit(True)
        else:
            self.login_valid.emit(False)

    # def validate_login(self, valid = False):
    #     if valid:
    #         self.setCurrentIndex(0)





# import bcrypt
# import sqlite3
# import os

# # Database setup
# DB_FILE = "users.db"

# def initialize_database():
#     """Initialize the SQLite database to store user credentials."""
#     conn = sqlite3.connect(DB_FILE)
#     cursor = conn.cursor()
#     cursor.execute("""
#         CREATE TABLE IF NOT EXISTS users (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             username TEXT UNIQUE NOT NULL,
#             password_hash TEXT NOT NULL
#         )
#     """)
#     conn.commit()
#     conn.close()

# def hash_password(password):
#     """Hash a password using bcrypt."""
#     salt = bcrypt.gensalt()
#     hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
#     return hashed

# def verify_password(password, hashed):
#     """Verify a password against a stored hash."""
#     return bcrypt.checkpw(password.encode('utf-8'), hashed)

# def register_user(username, password):
#     """Register a new user with a hashed password."""
#     conn = sqlite3.connect(DB_FILE)
#     cursor = conn.cursor()
#     try:
#         password_hash = hash_password(password)
#         cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
#         conn.commit()
#         print(f"User '{username}' registered successfully.")
#     except sqlite3.IntegrityError:
#         print(f"Error: Username '{username}' already exists.")
#     finally:
#         conn.close()

# def authenticate_user(username, password):
#     """Authenticate a user by verifying their password."""
#     conn = sqlite3.connect(DB_FILE)
#     cursor = conn.cursor()
#     cursor.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
#     result = cursor.fetchone()
#     conn.close()

#     if result:
#         stored_hash = result[0]
#         if verify_password(password, stored_hash.encode('utf-8')):
#             print("Authentication successful!")
#             return True
#         else:
#             print("Invalid password.")
#     else:
#         print("User not found.")
#     return False

# # Main application logic
# if __name__ == "__main__":
#     initialize_database()

#     print("1. Register")
#     print("2. Login")
#     choice = input("Choose an option (1/2): ")

#     if choice == "1":
#         username = input("Enter a username: ")
#         password = input("Enter a password: ")
#         register_user(username, password)
#     elif choice == "2":
#         username = input("Enter your username: ")
#         password = input("Enter your password: ")
#         authenticate_user(username, password)
#     else:
#         print("Invalid choice.")

# class TypewriterEffect(QWidget):
#     def __init__(self):
#         super().__init__()

#         # Set up the UI
#         self.setWindowTitle("Typewriter Effect")
#         self.resize(400, 200)

#         self.layout = QVBoxLayout()
#         self.label = QLabel("")  # Label to display the text
#         self.label.setWordWrap(True)  # Enable word wrapping
#         self.layout.addWidget(self.label)

#         self.start_button = QPushButton("Start Typing")
#         self.start_button.clicked.connect(self.start_typing)
#         self.layout.addWidget(self.start_button)

#         self.setLayout(self.layout)

#         # Variables for the typewriter effect
#         self.full_text = "This is an example of a typewriter effect in PySide6. The text appears slowly, one character at a time."
#         self.current_index = 0
#         self.timer = QTimer()
#         self.timer.timeout.connect(self.update_text)

#     def start_typing(self):
#         """Start the typewriter effect."""
#         self.current_index = 0
#         self.label.setText("")  # Clear the label
#         self.timer.start(50)  # Set the interval (50ms per character)

#     def update_text(self):
#         """Update the label with the next character."""
#         if self.current_index < len(self.full_text):
#             self.label.setText(self.label.text() + self.full_text[self.current_index])
#             self.current_index += 1
#         else:
#             self.timer.stop()  # Stop the timer when the text is fully displayed

# If you want to store passwords securely in a database for a Python desktop app, you should never store them in plain text.
# Instead, store a hashed version using a strong algorithm like bcrypt or Argon2.
# Here’s a secure, complete, and runnable example using bcrypt with SQLite:

# Pythonimport sqlite3
# import bcrypt

# # -----------------------------
# # Database setup
# # -----------------------------
# def init_db():
#     conn = sqlite3.connect("users.db")
#     cursor = conn.cursor()
#     cursor.execute("""
#         CREATE TABLE IF NOT EXISTS users (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             username TEXT UNIQUE NOT NULL,
#             password_hash TEXT NOT NULL
#         )
#     """)
#     conn.commit()
#     conn.close()

# # -----------------------------
# # Store a new user with hashed password
# # -----------------------------
# def store_user(username, password):
#     # Generate salt and hash password
#     salt = bcrypt.gensalt()
#     hashed = bcrypt.hashpw(password.encode('utf-8'), salt)

#     try:
#         conn = sqlite3.connect("users.db")
#         cursor = conn.cursor()
#         cursor.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)",
#                        (username, hashed.decode('utf-8')))
#         conn.commit()
#         print(f"User '{username}' stored successfully.")
#     except sqlite3.IntegrityError:
#         print(f"Error: Username '{username}' already exists.")
#     finally:
#         conn.close()

# # -----------------------------
# # Verify a user's password
# # -----------------------------
# def verify_user(username, password):
#     conn = sqlite3.connect("users.db")
#     cursor = conn.cursor()
#     cursor.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
#     row = cursor.fetchone()
#     conn.close()

#     if row is None:
#         print("User not found.")
#         return False

#     stored_hash = row[0].encode('utf-8')
#     if bcrypt.checkpw(password.encode('utf-8'), stored_hash):
#         print("Login successful!")
#         return True
#     else:
#         print("Invalid password.")
#         return False

# # -----------------------------
# # Example usage
# # -----------------------------
# if __name__ == "__main__":
#     init_db()

#     # Create a new user
#     store_user("alice", "MySecureP@ssw0rd")

#     # Attempt login
#     verify_user("alice", "MySecureP@ssw0rd")  # ✅ Correct
#     verify_user("alice", "wrongpassword")     # ❌ Incorrect


# # Why this is secure

# # bcrypt automatically salts passwords, preventing rainbow table attacks.
# # Only the hash is stored — even if the database is leaked, the original password is not exposed.
# # Verification uses bcrypt.checkpw() to compare the entered password with the stored hash.


# # ✅ Best Practices for Desktop Apps

# # Use hashed passwords for authentication.
# # If you need to store API keys or tokens, encrypt them instead (hashing is one-way).
# # Keep your database file in a secure location with proper file permissions.


# # If you want, I can also show you a version with Argon2, which is even stronger than bcrypt for modern security needs.
# # Do you want me to prepare that?
