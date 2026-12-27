
## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 2.1.1


import sys
from PySide6.QtWidgets import (QApplication, QFrame, QSizePolicy, QLabel, QVBoxLayout, QGraphicsOpacityEffect, QHBoxLayout,QWidget, QStackedWidget, QPushButton)
from PySide6.QtCore import QPropertyAnimation, QEasingCurve, QPoint, Qt
from PySide6.QtGui import QTransform, QPainter
from PySide6.QtWidgets import QFrame, QStyle, QStyleOption
from PySide6.QtGui import QPainter
 
from system_records import SystemIntelligence
from app.data_manager import Data
from page_manager import PageManager
from app.log_in import SignIn
from onboarding import Onboarding
            
from app.accounting.accounting2 import Accounting
from app.accounting.ledger import Ledger
from app.accounting.budget import Budgeting

from themes.main_black import MainBlack


## MainWindow class that serves as the main application window
class MainWindow(QWidget):
    """Central application. Exectutes all app pages and stores the system records for file management"""
    def __init__(self):
        super().__init__()
        from PySide6.QtGui import QPixmap
        self.setProperty("class", "income_source")
        self.logo = QLabel()
        pix = QPixmap("dreamscape_emblem.png")

        self.logo.setPixmap(pix.scaled(60, 50, Qt.KeepAspectRatio, Qt.SmoothTransformation))

    
        
        self.setWindowTitle("Dreamscapes Horizon")
        self.setGeometry(0, 0, 1520, 970)

        self.system = SystemIntelligence()  


        self.page_map = {}    # dictionary of page classes for controller
        self.currentWidget = None  # for navigation
        self.app_pages = None  # initialized after log-in
        
        
        self.onboarding  = Onboarding(self.system)
        self.sign_in = SignIn(self.system)    # sign in page is stored seperately in the stack
        self.core = QStackedWidget()    # Core stack hold the sign in page and page stack - central stack
        self.page_stack = QStackedWidget()   # holds and navigates all applcation pages
        self.base = QWidget()   # application foundation, main page for display
        
        
        
        self.page_layout = QHBoxLayout()
        main_layout = QVBoxLayout()
        self.base_layout = QVBoxLayout()
        self.button_layout = QHBoxLayout()
        self.theme = MainBlack()
        
        

        self.core.setObjectName("CoreStack")
        self.page_stack.setObjectName('PageStack')
        self.base.setObjectName("MainApp")
        self.sign_in.setObjectName("LoginPage") 
        self.onboarding.setObjectName("Onboarding")

        
        # sets the color and style for the underlying base app page
        self.core.setStyleSheet('''QStackedWidget {background-color : #0f0f0f; }''') # base color


    # ============================================
    #  widget and layout set-up 
    # ============================================



        self.initialize_navigation() # adds navigation buttons to base layout


        self.lib_ent = LibraryEntrance(1, "library")
        self.core.addWidget(self.sign_in)  # initialize the sign in page seperately
        # self.page_layout.addWidget(self.lib_ent)
        self.page_layout.addWidget(self.page_stack)
        self.base_layout.addLayout(self.page_layout)
   
        main_layout.addWidget(self.core) ## set core stacked widget as main layout
        
        self.setLayout(main_layout)  
        self.base.setLayout(self.base_layout)  ## set base layout for main app page
        self.core.setCurrentWidget(self.sign_in)  ## open app to sign in page
    
        self.sign_in.login_valid.connect(self.validate_user) # validation for log in signal in file_manager
        
        ## Navigation button connections to page stack
        self.library_nav.clicked.connect(lambda: self.enter_room('library'))
        self.dash_nav.clicked.connect(lambda: self.enter_room('living_room'))
        self.office_nav.clicked.connect(lambda: self.enter_room('office'))

    # ================================
    # Methods for main window
    # ===============================



    def initialize_main_app(self):
        """Iniializes the applcation pages by adding them to the stackedd widget. Only vaid after login"""
        self.core.addWidget(self.base) 
        self.app_pages.map_pages()

        if self.app_pages:
            for page in self.app_pages.pages:
                self.page_stack.addWidget(page)


    
    
    def initialize_navigation(self):
        """
        Navigation fnctionality for navigation tabs.  Pages use a signal to execute
        page changes. Adds all buttons to the BASE layout

        Attributes
        ---------
            button_size : StyleSheet
                uses the style sheed for button configuration
            self.files_nav : QPushButton
                files page navigation tab
            self.dash_nav : QPushButton
                home page navigatio tab
            self.transacctons_nave : QPushButton
                transactions page navigation tab

        Returns
        ------
            None
        """  
        button_size = self.theme.button_size
        self.library_nav = QPushButton("Library")
        self.dash_nav = QPushButton("Living Room")
        self.office_nav = QPushButton("Office")
        self.settings_button = QPushButton()
        self.settings_button_layout = QHBoxLayout()

        self.settings_button.setStyleSheet("QPushButton {border-top: 4px double #b1b1b1; border-bottom: 8px dashed #b1b1b1;  border-radius: 4px; background-color: #0f0f0f; color: #d1d1d1; font-size: 16px}")
        self.button_layout.addWidget(self.logo)
        for button in [self.dash_nav, self.office_nav, self.library_nav]:
            button.setFixedWidth(button_size)
            button.setStyleSheet(self.theme.BUTTON_THEME)
            self.button_layout.addWidget(button, 3)
        self.button_layout.addStretch()
        
        self.button_layout.addWidget(self.settings_button)
        self.base_layout.addLayout(self.button_layout)  
    

    
    
    
    def enter_room(self, page: int):
        """function for setting the page inedex based on navigation selection"""
        if page not in self.page_map:
            print(f"The file {page} does not exist")
            return        
        room = self.page_map[page]

        self.crossfade(outgoing = self.currentWidget, incoming=room)
    
    
    def validate_user(self, login_valid: bool):
        """Function to  validate user sign in.  R
        esponsible for initializing the  app"""
        print("validation accepted, loading main app")
        
        self.file_manager = Ledger() ## initialize ledger for file management
  
  
        self.file_manager.open_file_cabinet() ## open the file cabinet for access

        self.data_stream = Data(self.file_manager) ## initialize data manager for data handling and for notification stream
        self.accounting = Accounting(self.data_stream)
        self.budgeting = Budgeting(self.data_stream)
        self.comm = None
        
        ## Initialize the application pages after login is validated 
        self.app_pages = PageManager(self.system, self.data_stream, self.page_map, self.comm)
        self.system.controller = self.page_map
        self.system.data_stream = self.data_stream
        
        self.initialize_main_app()
        self.data_stream.initialize_data_stream() 
        self.system.connect_to_datastream(self.data_stream)
        self.data_stream.open_communications(self.system.communications)

        self.data_stream.update_environment() ## trigger message update to check for new user and display welcome message if needed
        
        self.core.setCurrentIndex(1)
        self.page_stack.setCurrentWidget(self.app_pages.living_room)
        self.currentWidget = self.app_pages.living_room

        

    def fade_in(self, widget, duration=50): 
        effect = QGraphicsOpacityEffect(widget) 
        effect.setOpacity(0)

        widget.setGraphicsEffect(effect) 
        anim = QPropertyAnimation(effect, b"opacity") 
        anim.setDuration(duration) 
        anim.setStartValue(0) 
        anim.setEndValue(1) 

        widget._fade_anim = anim # keep reference
        widget.setAttribute(Qt.WA_TransparentForMouseEvents, False)

        self.currentWidget = widget


    # def directional_reveal(self, duration=300):
    #     full_width = self.respons .width()
    #     full_height = widget.height()

    #     anim = QPropertyAnimation(widget, b"reveal")
    #     anim.setDuration(duration)
    #     anim.setStartValue(0)
    #     anim.setEndValue(full_width)

    #     def apply_mask(value):
    #         rect = QRect(0, 0, value, full_height)
    #         widget.setMask(QRegion(rect))

    #     anim.valueChanged.connect(apply_mask)
    #     anim.start()


    def crossfade(self, outgoing, incoming, duration=100):
        from PySide6.QtCore import QParallelAnimationGroup, QTimer
        
        # outgoing fade out

        out_effect = QGraphicsOpacityEffect(outgoing)
        outgoing.setGraphicsEffect(out_effect)
        out_anim = QPropertyAnimation(out_effect, b"opacity")
        out_anim.setDuration(duration)
        out_anim.setStartValue(1.0)
        out_anim.setEndValue(0.0)
        
        # incoming fade in
        in_effect = QGraphicsOpacityEffect(incoming)
        incoming.setGraphicsEffect(in_effect)
        in_effect.setOpacity(0)
        in_anim = QPropertyAnimation(in_effect, b"opacity")
        in_anim.setDuration(duration)   
        in_anim.setStartValue(0.0)
        in_anim.setEndValue(1.0)
        
        group = QParallelAnimationGroup()
        group.addAnimation(out_anim)
        group.addAnimation(in_anim)
        
        # switch page at midpoin
        
        self._crossfade = group  # keep reference
        # incoming.setParent(outgoing.parent())
        group.start()

        
       
        # incoming.setParent(self.page_stack)
        group.finished.connect(lambda: outgoing.setGraphicsEffect(None))
        group.finished.connect(lambda: incoming.setGraphicsEffect(None))
        QTimer.singleShot(duration//2 , lambda: self.page_stack.setCurrentWidget(incoming))

        self.currentWidget = incoming



    def fade_out(self, duration = 400):
        effect = QGraphicsOpacityEffect(self.forms_container) 
        self.forms_container.setGraphicsEffect(effect) 
        anim = QPropertyAnimation(effect, b"opacity") 
        anim.setDuration(duration) 
        anim.setStartValue(1) 
        anim.setEndValue(0) 
        # anim.start() 
        # self.forms_container._fade_anim = anim # keep reference

        from PySide6.QtCore import QSequentialAnimationGroup, QSize

        self.anim_group = QSequentialAnimationGroup()
        self.anim_group.addAnimation(anim)

        resize_animation = QPropertyAnimation(self.forms_container, b"size")
        resize_animation.setEndValue(QSize(0, 0))
        resize_animation.setDuration(400)
        self.anim_group.addAnimation(resize_animation)


        self.anim_group.start()
        self.forms_container._fade_anim = anim # keep reference
        self.forms_container.setAttribute(Qt.WA_TransparentForMouseEvents, True)

        self.forms_open = not self.forms_open
        
        
    def slide_to_widget(self, widget, direction="left"):
        """
        Slide to a specific widget.
        direction: 'left', 'right', 'up', 'down'
        """
        if self.currentWidget == widget:
            return
        animation_duration = 200
        current_index = self.page_stack.currentIndex()
        next_index = self.page_stack.indexOf(widget)
        
        if next_index == -1:
            return
        
        # Set up positions
        width = self.width()
        height = self.height()
        
        # Determine offset based on direction
        offset_map = {
            "left": QPoint(-width, 0),
            "right": QPoint(width, 0),
            "up": QPoint(0, -height),
            "down": QPoint(0, height)
        }
        
        offset = offset_map.get(direction, QPoint(-width, 0))
        

        
        # Position the next widget off-screen
        widget.setGeometry(0, 0, width, height)
        widget.move(self.width() if direction == "left" else -self.width() if direction == "right" else 0,
                   self.height() if direction == "up" else -self.height() if direction == "down" else 0)
        widget.show()
        widget.raise_()
        
        # Animate current widget out
        anim_out = QPropertyAnimation(self.currentWidget, b"pos")
        anim_out.setDuration(animation_duration)
        anim_out.setStartValue(QPoint(0, 0))
        anim_out.setEndValue(offset)
        anim_out.setEasingCurve(QEasingCurve.OutCubic)
        
        # Animate next widget in
        anim_in = QPropertyAnimation(widget, b"pos")
        anim_in.setDuration(animation_duration)
        anim_in.setStartValue(-offset)
        anim_in.setEndValue(QPoint(0, 0))
        anim_in.setEasingCurve(QEasingCurve.OutCubic)

        
        # Set current index when animation completes
        anim_in.finished.connect(lambda: self.page_stack.setCurrentWidget(widget))
        self.currentWidget = widget
        
        anim_out.start()
        anim_in.start()
        
        # Keep references to prevent garbage collection
        self._anim_out = anim_out
        self._anim_in = anim_in
        
    def get_settings_widget(self):
        return self.settings_button


class Doorway(QFrame):
    def __init__(self, location: int):
        super().__init__()
        self.location = location
        self.setMinimumHeight(400)
        # self.setMaximumWidth(350)
        self.setMinimumWidth(20)
        self.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
      
    # Add this exact method to your class:
    def paintEvent(self, event):
        opt = QStyleOption()
        opt.initFrom(self)
        painter = QPainter(self)
        self.style().drawPrimitive(QStyle.PE_Widget, opt, painter, self)
        super().paintEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.card_clicked.emit(self.location)
  


class LibraryEntrance(Doorway):

    # card_clicked = Signal(int)

    def __init__(self, location:int, name:str):
        super().__init__(location)
        self.enteryway = QFrame()
        self.doorjamb = QFrame(self.enteryway)
        self.setObjectName("libraryEntrance")
        self.doorjamb.setObjectName("libraryDoorjamb")
        self.enteryway.setObjectName("libraryEntryway")
        # self.setStyleSheet("/* reset */")
        # self.setStyleSheet("QFrame#doorjamb { border-right: 2px outset #d1d1d1; }")
        # self.doorjamb.setStyleSheet("/* reset */")
        # self.doorjamb.setStyleSheet("QFrame#doorjamb { border-right: 2px outset #d1d1d1; }")
        # self.enteryway.setStyleSheet("/* reset */")
        # self.enteryway.setStyleSheet("QFrame#doorjamb { border-right: 2px outset #d1d1d1; }")

        # If using PySide6:
        # from PySide6.QtCore import Qt
        # self.doorjamb.setAttribute(Qt.WA_StyledBackground, True)
        # self.enteryway.setAttribute(Qt.WA_StyledBackground, True)
        # If using PySide2:
 
        # self.setStyleSheet("")
        # self.style().unpolish(self)
        # self.style().polish(self)
        # self.update()

        # self.enteryway.setStyleSheet("")
        # self.enteryway.style().unpolish(self.enteryway)
        # self.enteryway.style().polish(self.enteryway)
        # self.enteryway.update()

        # self.doorjamb.setStyleSheet("")
        # self.doorjamb.style().unpolish(self.enteryway)
        # self.doorjamb.style().polish(self.enteryway)
        # self.doorjamb.update()
        
        self.location = location
        self.name = name
        # self.setStyleSheet("QFrame#libraryEntrance {border-top: 2px ridge #ab324c; border-left: 2px ridge ab324c; border-right: 2px ridge ab324c; border-radius: 50px;}")
        self.v_layout = QVBoxLayout()
        self.setLayout(self.v_layout)
        # self.setFrameShape(QFrame.NoFrame)
        # self.setFrameShadow(QFrame.Raised)
        # self.setLineWidth(0)
        # self.seperator = QFrame()
        # self.setMinimumWidth(20)
        # meh = QLabel("Library")
        # moo = QVBoxLayout()
        # moo.addWidget(meh)



        self.doorjamb.setMinimumWidth(40)
        # self.enteryway.setMinimumWidth(50)
        # self.enteryway.setFrameShadow(QFrame.NoFrame)
        # self.enteryway.setLineWidth(2)
        # self.doorjamb.setLayout(moo)
        # self.enteryway.setFrameShape(QFrame.VLine)
        # self.enteryway.setFrameShadow(QFrame.Sunken)
        # self.enteryway.setLineWidth(0)
        self.doorjamb.setStyleSheet("QFrame#libraryDoorjamb {border-left: 1px ridge #d1d1d1; border-right: 3px ridge #d1d1d1; background-color: #0f0f0f;}")
        # self.enteryway.setStyleSheet("QFrame#libraryEntryway {border-left: 2px outset #d1d1d1; border-right: 2px outset #d1d1d1; bakcground-color: #d1d1d1;}")
        self.v_layout.addWidget(self.doorjamb, Qt.AlignBottom)

class VerticalLabel(QLabel):
    """A QLabel that draws its text vertically."""
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setAlignment(Qt.AlignCenter)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Rotate the painter 90 degrees counterclockwise
        transform = QTransform()
        transform.rotate(-90)
        painter.setTransform(transform, True)

        # Draw the text at the rotated position
        # After rotation, x/y coordinates swap meaning
        painter.drawText(-self.height(), self.width() // 2 + self.fontMetrics().height() // 2, self.text())

# class Doorway(QFrame):
#     def __init__(self, location: int):
#         self.location = location
#         self.setMaximumHeight(300)
#         self.setMaximumWidth(350)
#         self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Minimum)

#     def mousePressEvent(self, event):
#         if event.button() == Qt.LeftButton:
#             self.card_clicked.emit(self.location)


# class LibraryEntrance(Doorway):

#     # card_clicked = Signal(int)

#     def __init__(self, location:int, name:str):
#         super().__init__(location)
#         # self.setObjectName("libraryEntrance")
#         self.location = location
#         self.name = name

#         self.v_layout = QVBoxLayout()
#         self.setLayout(self.v_layout)
#         # self.seperator = QFrame()
#         # self.seperator.setFrameShape(QFrame.VLine)
#         # self.seperator.setLineWidth(2)
        
#         self.doorjamb = QFrame()
#         self.enter = QFrame()
#         self.doorjamb.setFrameShape(QFrame.VLine)
#         self.doorjamb.setLineWidth(2)
#         self.doorjamb.setStyleSheet("""QFrame#libraryEntrance {border-radius: 10px; background-color: #d1d1d1;}""")
#         self.v_layout.addWidget(self.doorjamb)

#         # self.setMaximumHeight(300)
#         # self.setMaximumWidth(350)
   
#         # self.setStyleSheet("QFrame#{name} { border: 2px solid steelblue; background-color: transparent;}")
#         # self.v_layout.setAlignment(Qt.AlignCenter | Qt.AlignCenter)
#         # self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Minimum)
#         # self.setStyleSheet("QFrame")

#     def mousePressEvent(self, event):
#         if event.button() == Qt.LeftButton:
#             self.card_clicked.emit(self.location)


if __name__ == "__main__":
    app = QApplication(sys.argv) 
    screen = app.primaryScreen()
    size = screen.availableGeometry() 

    
    w = int(size.width() * 0.8)
    h = int(size.height() * 0.8)
    print(f"W:  {w}  H: {h}")
    
    main_window = MainWindow()

    # main_window.setGeometry(0, 0, w, h)
    main_window.setWindowTitle("DrecTech Financial Development")
    main_window.show()
    sys.exit(app.exec())


# class Reciever:
#     def __init__(self):


# AMOUNT  of the goal
# date to reach the goal
# goal category (savings, debt repayment, investment)
#




