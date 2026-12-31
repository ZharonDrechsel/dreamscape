from datetime import  date
import sqlite3
import bcrypt
import sys
import re



from PySide6.QtGui import QColor, QPixmap
from PySide6.QtCore import (Qt, Signal, QTimer, QVariantAnimation, QEasingCurve, QPropertyAnimation)
from PySide6.QtWidgets import (QVBoxLayout,QWidget, QHBoxLayout, QTextEdit, QLineEdit, 
                               QApplication, QFrame, QTextBrowser, QFormLayout, QGraphicsOpacityEffect,
                               QLabel, QStackedLayout, QSizePolicy, QSpacerItem)


from system_records import SystemIntelligence
from app.gui.account_balance_update_form import AccountBalanceUpdateForm
from app.gui.components.form import IncomeEntryRequest
from app.gui.components.form import FixedExpenseUpdateRequest

from app.accounting.ledger import Ledger
from app.accounting import statements as file
from app.accounting.accounting2 import Accounting
from app.interpreter import Interpreter
from app import semantics as prep
from datetime import  date
import sqlite3
import re



ONBOARDING = {
    "intro" :               "Hello, thanks for trying DreamScape!\n\nLet's get your accounts set up and familar with the evnironment"\
                            "get into the app and start budgeting.\n\n\n"\
                            "Ready?",

    "page_two_intro" :      "DreamScape Finanical is powered by double entry accounting "\
                            "and uses natrual langruage for processing requests, queiries, updates, and more, so you don't need to memorize any command prommpts."
                            "\n\nOver time DreamScape will become more familiar with how you interact and adapt to your needs.",


    "user_account_setup" :  "First let's get your account credentials set up. Your login will default to auto-login. You can disable it at any time\n\n"
                            "Please enter a username according to the guidelines.",


    "password_entry" :      "Now enter a password.",
    

    "page_two_follow_up" :  "I can store your primary account for a default account. Dreamscape offers a number of default accounts,"\
                            "Listed below are the man asset accounts you can set as your default."
                            "\n\nWhat is your primary account?",

    "balance_entry" :       "Next we can get your starting balances entered. Alternative to text entry, "\
                            "forms are availible for easy access or mass entry.\n\nUpdate the balances for each secion seperately and let me know when you're finished.",

    "cash_flow_entry" :    "Now we can set up any incomes or expenses you have. If you don't have any or want to skiip this step, "\
                            "you can enter them from the app later.\n\nWould you like to add some cash flow items now?",


    "page_four_intro" :     "If you have any incomes or bills you want to enter, type 'enter salary' or 'add new bills', or if you want to "\
                            "do it later, you can skip this step to finish onboarding."
}



ONBOARDING_CONTENT = {"user_name_entry" : "USER NAME         PASSWORD\n"
                      "______________________________________________________________________________________\n"                                             
    "◔ Must be at least 3 characters\n◔ Use only letters, numbers, and underscores\n"
    "                                                        ◔ Must contain at least 8 characters.\n"
    "                                                        ◔ Must contain at least one Uppercase letter.\n"
    "                                                        ◔ Must contain at least one lowercase letter.\n"
    "                                                        ◔ Must contain at least one special character"
}




class Onboarding(QWidget):

    """
    First‑run onboarding module that introduces the system’s structure,
    core concepts, and initial actions. Guides the user through optional
    setup steps and prepares them for navigation and data entry.

    Conceptual sections:
        - Orientation: what the system is and how it works
        - Concepts: system_records, data_stream, ledger, comm
        - First Action: choose to enter balances or explore
        - Completion: transition to LivingRoom or form injection
    """

    def __init__(self, system):
        super().__init__()
        self.setGeometry(0, 0, 600, 800)
        self.setStyleSheet("QWidget {background: #000000;}")
        
        self.system = system
        self.comm = self.system.communications
        self.ONBOARDING_MESSAGES = ONBOARDING
        self.ledger = Ledger()
        self.file_cabinet = self.ledger.file_cabinet
        self.accounts = file.load_accounts_db()
   
#=======================================================
#                   Widgets and Layouts
#=======================================================


        self.onboarding_frame = QFrame()            # container for central display
        self.onboarding_layout = QVBoxLayout()
        self.stack_container = QWidget()
        self.onboarding_stack = QStackedLayout()    # pages for the onboarding process
        self.page_layout = QVBoxLayout()            # For vertical alignment of header - stack 
        self.placement_layout = QHBoxLayout()       # for arangement of left panel - stack
        self.page_widget = QWidget()                # for placement into the stack

        self.progress_frame = QFrame()              # left panel widget
        self.progress_layout = QVBoxLayout()        # vertical layout for onboarding progress
        self.utility_layout = QHBoxLayout()
        self.environment = OnboardingEnvironment()  # communications module
        self.bottom_spacer = QSpacerItem(0, 150)
        self.logo_frame = QFrame()

        self.top_frame = QFrame()                   # top header container
        self.top_layout = QHBoxLayout()             # top header layout
        self.user_login_frame = QFrame()
        self.password_login_frame = QFrame()
        self.user_login_layout = QFormLayout()
        self.password_login_layout = QFormLayout()

#=======================================================
#                   Custom Content
#=======================================================


        # -------- Logo and headers -------------
        self.logo = QLabel()
        self.pix = QPixmap("dreamscape_emblem.png")
        self.logo.setPixmap(self.pix.scaled(200, 200, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        
        self.progerss_header = QLabel("Onboarding")
        self.header = QLabel("Welcome to DreamScape! Its not just budgeting - it's your future.")
        self.test_lable = QLabel("• Natural Langurage Processing\n•Double Entry Accounting\n•Dynamic User Entry")
        self.test_lable.setStyleSheet("""QLabel {background: transparent; font-size:32px; color: #2a1bac;}""")

        self.user_bullets = [QLabel("◔"), QLabel("◔")]
        self.password_bullets = [QLabel("◔"), QLabel("◔"), QLabel("◔"), QLabel("◔")]
        self.user_labels = [QLabel("Must contain at least 5 letters."), QLabel("Only use letters, numbers, or underscores.")]
        self.user_labels = [QLabel("Must contain at least 5 letters."), QLabel("Only use letters, numbers, or underscores.")]
        self.password_labels = [QLabel("Must contain at least 8 letters."), QLabel("Must contain at least one Uppercase letter."),
                                QLabel("Must contain at least one lowercase letter."), QLabel("Must contain at least one special character.")]
        
        self.steps = {"intro" : QLabel("Introduction"), 
                "user_account_setup" : QLabel("Account Setup"),
                "page_two_follow_up" : QLabel("Primary Account"),
                "balance_entry" : QLabel("Account Balances")}

        # --------- Communication Channel -----------

        self.balance_form = AccountBalanceUpdateForm()

        self.response = self.environment.response_info
        self.entry = self.environment.interaction_window
        self.response.setObjectName("onboarding_module")

        self.current_step = "start"

        self._configure_layouts()
        self._assemble_widgets()
        self._style_page()
        self.set_content_styling()
        self._connect_signals()
        self.show_account_forms("assets")

 

    
# ==========================================================
#                   Configuration and Assembly
# =========================================================



    def _configure_layouts(self):
        """Sets the layouts the frames for the foundation and sets conten margisn."""
        self.setLayout(self.placement_layout)
        self.page_widget.setLayout(self.page_layout)  
        self.top_frame.setLayout(self.top_layout)
        self.progress_frame.setLayout(self.progress_layout)
        self.onboarding_frame.setLayout(self.onboarding_layout)
        self.stack_container.setLayout(self.onboarding_stack)

        self.placement_layout.setContentsMargins(15, 15, 15, 15)
        self.onboarding_layout.setContentsMargins(5, 5, 5, 5)

        self.progress_layout.setSpacing(25)

        self.user_login_frame.setLayout(self.user_login_layout)
        self.password_login_frame.setLayout(self.password_login_layout)

        self.progress_layout.setAlignment(Qt.AlignLeft | Qt.AlignTop)
        self.page_layout.setAlignment(Qt.AlignTop)
        self.onboarding_stack.setAlignment(Qt.AlignLeft | Qt.AlignCenter)


    def _assemble_widgets(self):
        """Load order is exact, do not alter without permission"""
        
        # ------ left progress frame, top header, and the middle units -------
        
        self.placement_layout.addWidget(self.progress_frame, 1)
        self.page_layout.addWidget(self.top_frame)
        self.page_layout.addWidget(self.onboarding_frame)
        self.placement_layout.addWidget(self.page_widget, 2)
        
        # --------- heaers and logos ---------
        
        self.top_layout.addWidget(self.header)
        self.progress_layout.addWidget(self.logo)
        self.progress_layout.addWidget(self.progerss_header)
        
        # ------------ onboarding seciton with response unit --------
        
        self.onboarding_frame.setObjectName("main_frame")
        self.onboarding_layout.addWidget(self.response, 2)
        self.onboarding_layout.addWidget(self.stack_container, 1)
        self.onboarding_stack.addWidget(self.test_lable)
        self.onboarding_stack.addWidget(self.user_login_frame)
        self.onboarding_stack.addWidget(self.password_login_frame)
        self.onboarding_stack.addWidget(self.balance_form)
        # ------------ user entry ------------

        self.utility_layout.addWidget(self.entry, Qt.AlignCenter)
        self.page_layout.addLayout(self.utility_layout, Qt.AlignCenter)
        self.user_login_layout.addRow(self.user_bullets[0], self.user_labels[0])
        self.user_login_layout.addRow(self.user_bullets[1], self.user_labels[1])
        self.password_login_layout.addRow(self.password_bullets[0], self.password_labels[0])
        self.password_login_layout.addRow(self.password_bullets[1], self.password_labels[1])
        self.password_login_layout.addRow(self.password_bullets[2], self.password_labels[2])
        self.password_login_layout.addRow(self.password_bullets[3], self.password_labels[3])



        for (classification, label), button in zip(self.balance_form.account_types.items(), self.balance_form.panel_buttons):
            button.clicked.connect(lambda _, c=classification: self.show_account_forms(c))

        self.balance_form.update_accounts_button.clicked.connect(self.get_updates)


    def _style_page(self):
        """Styling for widgets, layouts, lables and frames"""
        self.header.setObjectName("onboarding_header")
        self.onboarding_frame.setObjectName("main_frame")
        
        self.test_lable.setAlignment(Qt.AlignCenter | Qt.AlignCenter)

        self.onboarding_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Expanding)
        self.progress_frame.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Expanding)
        self.top_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Preferred)
        self.entry.setMaximumHeight(75)
        self.entry.setMaximumWidth(600)
        
        self.progerss_header.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)

        self.onboarding_frame.setStyleSheet("""
                QFrame#main_frame { 
                                    background: transparent; 
                                    border-top: 2px outset #202a32; 
                                    border-bottom: 2px outset #202a32; 
                                    border-right: 2px outset #202a32;}""")



        self.entry.setStyleSheet("""
                    QLineEdit {font-size: 20px; 
                                 background-color: #0f0f0f; 
                                 border: 3px outset #0d1f3c; 
                                 border-radius: 3px;}""")
        
        
        self.response.setStyleSheet("""
            QTextBrowser#onboarding_module  {
                    color:#cdcdcd; 
                    border: none; 
                    background: transparent; 
                    font-family: 'Nexa'; 
                    font-size: 26px;} """ )

                                    
        self.response.viewport().setStyleSheet("""
            background: qlineargradient(
                    x1:0, y1:0, x2:0, y2:1,
                    stop:0 #2d2222,
                    stop:1 #000000

    );              padding-left: 15px;
                    padding-top: 5px;
""")    

        self.header.setStyleSheet("""
                QLabel { 
                        color: #4682b4; 
                        background: transparent; 
                        border: none; 
                        font-family: 'Cabin'; 
                        font-size: 38px; 
                        padding-bottom: 15;}""")
        
        self.progerss_header.setStyleSheet("""
                QLabel {
                    color: #4682b4; 
                    border: none; 
                    background: transparent; 
                    font-family: 'Cabin'; 
                    font-size: 32px;
                    padding-top: 10px;
                    text-align: 'center';}
                                        """)


        self.progress_frame.setStyleSheet("""
            QFrame {border-right: 2px outset #c2c2c2; border-radius: 15px;}""")


    def set_content_styling(self):
        for label in self.user_bullets:
            label.setStyleSheet("QLabel {font-size: 26px; color: gold; font-family: 'Cabin';}")
        for label in self.password_bullets:
            label.setStyleSheet("QLabel {font-size: 24px; color: gold; font-family: 'Cabin';}")
        for label in self.user_labels:
            label.setStyleSheet("QLabel {font-size: 24px; color: #4682b4; font-family: 'Cabin';}")
        for label in self.password_labels:
            label.setStyleSheet("QLabel {font-size: 24px; color: #4682b4; font-family: 'Cabin';}")

        for label in self.steps.values():
            label.setStyleSheet("QLabel {font-size: 28px; color: #4682b4; font-family: 'Cabin';}")
            label.setVisible(False)
            self.progress_layout.addWidget(label)
            


# ========================================================
#               Process Methods
# ========================================================

    # ------------- Managers ------------

    def manage_onboarding(self, message:str):
        match self.current_step:
            case "start":
                self.display_system_message(self.ONBOARDING_MESSAGES['page_two_intro'])
                QTimer.singleShot(15000, lambda: self.fade_in(self.steps['user_account_setup']))
                QTimer.singleShot(20000, lambda: self.display_system_message(self.ONBOARDING_MESSAGES['user_account_setup']))
                self.user_login_frame.setVisible(False)
                QTimer.singleShot(25000, lambda: (
    self.onboarding_stack.setCurrentIndex(1),
    self.fade_in(self.onboarding_stack.currentWidget())
))
                self.current_step = "user_entry"
                return
            case "user_entry":
                self.save_user_name(message)
                self.current_step = "password_entry"
                self.display_system_message("Hang on....")
                # QTimer.singleShot(8000, lambda: self.fade_in(self.steps['page_two_follow_up']))
                QTimer.singleShot(15000, lambda: self.display_system_message(self.ONBOARDING_MESSAGES['password_entry']))
                self.password_login_frame.setVisible(False)
                QTimer.singleShot(25000, lambda: (
    self.onboarding_stack.setCurrentIndex(2),
    self.fade_in(self.onboarding_stack.currentWidget())
))
                return
            case  "password_entry":
                self.save_password(message)
                self.current_step = "primary_account"
                self.display_system_message("Setting up your account")
                QTimer.singleShot(8000, lambda: self.fade_in(self.steps['page_two_follow_up']))
                QTimer.singleShot(15000, lambda: self.display_system_message(self.ONBOARDING_MESSAGES['page_two_follow_up']))
                return
            case "primary_account":
                self.evaluate_primary(message)
                self.current_step = "enter_balances"
                self.display_system_message("I'm setting you your primary account now...")
                QTimer.singleShot(10000, lambda: self.fade_in(self.steps['balance_entry']))
                self.balance_form.setVisible(False)
                QTimer.singleShot(25000, lambda: (
    self.onboarding_stack.setCurrentIndex(3),
    self.fade_in(self.onboarding_stack.currentWidget())
))
                QTimer.singleShot(15000, lambda: self.display_system_message(self.ONBOARDING_MESSAGES['balance_entry']))

    def _manage_progress(self):
        match self.current_step:
            case "start":
                self.fade_in(self.steps['user_account_setup'])
                return
            case "user_account_setup":
                self.fade_in(self.steps['page_two_follow_up'])
                return
            case "page_two_follow_up":
                self.fade_in(self.steps['balance_entry'])
                return




    # ------------- Messaging and disppay --------------

    def display_system_message(self, content, position = False):
            """ Display system messages with a typewriter effect in the response text browser."""
            self.response.clear()
            self.current_index = 0
            self.timer = QTimer()
            
            self.timer.timeout.connect(lambda: self.update_text(content, centered = position))
            QTimer.singleShot(200, lambda: self.start_typing())

    
    def start_typing(self):
        """Start the typewriter effect.""" 
        self.timer.start(35)  # Set the interval (50ms per character)


    def update_text(self, text, centered = False):
        """Update the label with the next character."""
        if self.current_index < len(text):
            if centered:
                self.response.setHtml(f"<p style='text-align: center; color:#cdcdcd; font-family:Nexa; font-size:26px;'>{text}</p>")
            else:
                self.response.setText(text[:self.current_index])
            self.current_index += 1
            self.response.verticalScrollBar().setValue(
                self.response.verticalScrollBar().maximum()
            )
        else:
            self.timer.stop()  # Stop the timer when the text is fully displayed


    # ------------ validations and file management ---------

    def validate_password(self, password):
        """password structure verifcation"""
        if len(password) < 8:
            return False, "Password must be at least 8 characters"
        if not re.search(r'[A-Z]', password):
            return False, "Must contain at least one uppercase letter"
        if not re.search(r'[0-9]', password):
            return False, "Must contain at least one number"
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            return False, "Must contain at least one special character"
        return True, "OK"


    def validate_username(self, username):
        """user name structure verification"""
        if len(username) < 3:
            return False, "Username must be at least 3 characters"
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            return False, "Username can only contain letters, numbers, and underscores"
        return True, "OK"
    

    def save_user_name(self, text:str):
        """save user name to user db and update first use dates"""
        conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\user.db')
        c = conn.cursor()
        today = date.today()

        print(f"saving user name -- {text}")
        valid, message = self.validate_username(text)
        print(f"Message valid -- {valid}, {message}")
        if valid:
            try:
                data = (1, text, '', today, today, 1)
                c.execute('''INSERT INTO user_information (id, user_name, password, initialize_date, last_open, onboarding_complete) 
             VALUES (?, ?, ?, ?, ?, ?)''', data)
                conn.commit()
            except Exception as e:
                print(f"Save Error -- {e}")
                return
            finally:
                conn.close()
        else:
            self.display_system_message(message)
            return
        return


    def save_password(self, message):
        """save and hash password"""
        valid, text = self.validate_password(message)

        if valid:
            hashed = self.hash_password(message).decode('utf-8')
            try:
                conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\user.db')
                c = conn.cursor()
                c.execute("UPDATE user_information SET password = ? WHERE id = 1", (hashed,))
                conn.commit()
            except Exception:
                print("The password failed to save")
                return
            finally:
                conn.close()
        else:
            self.display_system_message(text)
            return
    

    def evaluate_primary(self, message):
        print(f"received account message {message}")
        primary = None
        grams = {"savings" :  ['sa', 'av', 'vi', 'in', 'ng', 'gs'],
                "business" : ['bu', 'us', 'si', 'in', 'ne', 'es', 'ss'],
                "checking" : ['ch', 'he', 'ec', 'ck', 'ki', 'in', 'ng']}
        
        bi = [message[i:i+2] for i in range(len(message)-1)]
        bi_set = set(bi)
        matched=0
        score = 0
        print(bi)
        for account, grams_list in grams.items():
            for i, pair in enumerate(grams_list):
                if bi[i] == pair:
                    matched+=1
            
        score = matched / len(grams_list)

        print(score)
        if score >= 0.50:
            primary = account
        else:
            self.display_system_message("Sorry I don't recognize that account. Use one the asset accounts from the list below.")
            return
        
        print(primary)
        if not primary:
            self.display_system_message("Sorry I don't recognize that account. Use one the asset accounts from the list below.")
            return
        self.save_primary(primary)


    def save_primary(self, account:str):
        try:
            conn = sqlite3.connect(r'\Users\zdrec\projects\fin_app\user.db')
            c = conn.cursor()
            c.execute("UPDATE user_information SET primary_account = ? WHERE id = 1", (account,))
            conn.commit()
        except Exception:
            print("The account failed to save")
            return
        finally:
            conn.close()
            
    # ------- Animations --------

    def _gesture(self):            
        self.anim = QVariantAnimation()
        self.anim.setStartValue(QColor("#1a1a4e"))   # dim blue
        self.anim.setEndValue(QColor("#4a90d9"))     # bright blue
        self.anim.setDuration(400)
        self.anim.setLoopCount(2)  # pulse twice then stop
        self.anim.setEasingCurve(QEasingCurve.InOutSine)

        self.anim.valueChanged.connect(lambda color: 
            self.entry.setStyleSheet(f"border: 2px solid {color.name()};")
        )

        self.anim.start()


    def fade_in(self, widget:QLabel, duration=2000): 
        effect = QGraphicsOpacityEffect(widget) 
        effect.setOpacity(0)
        widget.setVisible(True)
        widget.setGraphicsEffect(effect) 
        # self.progress_layout.addWidget(widget)
        anim = QPropertyAnimation(effect, b"opacity") 
        anim.setDuration(duration) 
        anim.setStartValue(0) 
        anim.setEndValue(1) 

        widget._fade_anim = anim # keep reference
        anim.start()
        widget.setAttribute(Qt.WA_TransparentForMouseEvents, False)

        self.currentWidget = widget
    # ---------- Connections and helper functions ----------------

    def _connect_signals(self):
        self.environment.send.connect(self.manage_onboarding)
        QTimer.singleShot(500, lambda: self.fade_in(self.steps['intro']))
        QTimer.singleShot(1000, lambda: self.display_system_message(self.ONBOARDING_MESSAGES['intro']))
        
    def hash_password(self, password):
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    def verify_password(self, password, hashed):
        return bcrypt.checkpw(password.encode('utf-8'), hashed)

    def get_updates(self):
        """Get updates from the form entry"""
        data = self.balance_form.pass_data(accounts = self.accounts)
        try:
            key = next(iter(data))
        except Exception as e:
            print("form error", e)
        files = data[key]
        new_data = files['data']
        self.update_account(new_data)

    def show_account_forms(self, classification):
        """Show the account update form for the specified classification"""
        self.balance_form.show_account_update_fields(classification, self.accounts)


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
             
            print(f"Missing information for updating accounts: {missing}")
            return
        
        # matches names and amounts (assumes key: value pais)
        pairs = list(zip(info['account_name'], info['float_value']))
        name = None
        amount = None
        print(info['account_name'])
        print(info['float_value'])
        for i, (key, value) in enumerate(pairs):
            for account in self.accounts:
                if account.account_name == key:
                    name = key
                    check = prep.float_context(value)
                    if check:
                        amount = value
                    else:
                        print(f"Invalid float value for account balance: {value}")
                        return
                    print(f"balance before -- {account.account_balance}")
                    account.account_balance = float(amount) 
                    print(f"balance after -- {account.account_balance}")

        if name and amount:
            message =f"Your {name} account has been changed to ${account.account_balance}"
        else:
            message = "An account has been updated"
        print(message)
        # self.ledger.save_accounts_ledger()
        file.write_accounts_db(self.accounts)
        # self.data_stream.update_data()
        # self.data_stream.finalize_update(notification = message)
    



class Environments(QWidget):

    send = Signal(str)

    def __init__(self):
        super().__init__()    
    def send_message(self, message):
        pass
    def receive_message(self, message):
        pass
        




class OnboardingEnvironment(Environments):

    send = Signal(str)

    def __init__(self):
        super().__init__()
        self.setObjectName("OBEnvironment")
        self.interaction_window = QueryLineEdit()
        self.interactive_layout = QVBoxLayout()
        self.response_info = QTextBrowser()
        self.request_layout = QHBoxLayout()

        self.interaction_window.setText('Communications are active')

        self.response_info.setReadOnly(True)
        self.interaction_window.returnPressed.connect(self.send_message)
        self.interaction_window.setSizePolicy(
    QSizePolicy.Minimum,
    QSizePolicy.Minimum
)
    def send_message(self):
        query = self.interaction_window.text().strip()
        self.send.emit(query)

    def handle_user_input(self, text):
        match self.current_step:
            case "intro_two":
                if text.lower() == "next step":
                    self.start_primary_account_step()


class CommandInput(QTextEdit):
    returnPressed = Signal()
    def keyPressEvent(self, event):
        if event.key() in (Qt.Key_Return, Qt.Key_Enter):
            self.returnPressed.emit()
            return
        super().keyPressEvent(event)

class QueryLineEdit(QLineEdit):
    def focusInEvent(self, event):
        self.clear()
        super().focusInEvent(event)



if __name__ == "__main__":
    app = QApplication(sys.argv) 
    screen = app.primaryScreen()
    size = screen.availableGeometry() 

    system  = SystemIntelligence()
    
    w = int(size.width() * 0.8)
    h = int(size.height() * 0.8)
    print(f"W:  {w}  H: {h}")
    
    main_window = Onboarding(system)

    # main_window.setGeometry(0, 0, w, h)
    main_window.setWindowTitle("DrecTech Financial Development")
    main_window.show()
    sys.exit(app.exec())



class IntrOnboarding(QFrame):
    def __init__(self):
        super().__init__()

        self.intro_frame = QFrame()                 # first page container
        self.intro_layout = QVBoxLayout()           # first page layout
        self.intro_frame.setLayout(self.intro_layout)
        self.intro_layout.setContentsMargins(25, 25, 25, 25)
        self.intro_layout.setAlignment(Qt.AlignTop)
        self.intro_frame.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Expanding)

