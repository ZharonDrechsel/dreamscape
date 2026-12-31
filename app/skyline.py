#!/usr/bin/env python3
# -*- coding: utf-8 -*-

## Zharon Drechesel
## 2023-10-01
# Pyside  financial developmnt
# v. 1.0.1



from cProfile import label

from PySide6.QtWidgets import  QVBoxLayout, QPushButton,  QWidget, QLabel, QGridLayout, QFrame, QStackedLayout
from PySide6.QtWidgets import  QHBoxLayout, QTextEdit
from PySide6.QtCore import Qt, QRect, QEasingCurve
from PySide6.QtCore import  QPropertyAnimation,Signal
from PySide6.QtGui import QFontDatabase, Qt, QPixmap, QFont
from PySide6.QtWidgets import  QSizePolicy
from matplotlib import container
from .gui.components.horizon import HorizonWindow
from  PySide6.QtCore import QTimer
# from .gui.graphs import GoalProgress
from .gui.graphs.budget_performance import GoalProgress
                                                    



class SkyLine(QFrame):

    """
    SkyLine represents the top section of the application UI, including the header and horizon panel.
    It displays account balances and provides a dropdown forecast panel for financial insights.
    Designed to be integrated into the main application window as a modular, emotionally resonant component.


    Methods
    -------
    __init__()
        Initializes the SkyLine widget, sets up layouts, and populates account information.

    Attributes
    ----------
    horizon_expanded : bool
        Class Level atribute - Tracks the state of the horizon panel for animation.
    horizon_frame : QFrame
        `Container for the dropdown forecast panel
    horizon_layout : QVBoxLayout
        Layout for the dropdown forecast panel.
    forecast_frame : QFrame
        Container for forecast information.
    forecast_layout : QVBoxLayout
        Layout for the forecast frame.
    balance_frame : QFrame
        Frame for holding the balances layout and all the labels.
    balance_layout : QHBoxLayout
        Layout for the balance frame.
    sky_widget : QFrame
        Container for the balance layout to display amounts.
    sky_layout : QHBoxLayout
        Layout for the sky widget to hold the balance layout.
    landscape_layout : QHBoxLayout
        Layout for the horizontal arrangement of the horizon panel.

    Data Maps
    ---------
    amount__map : dict
        Maps account types to their corresponding QLabel widgets for amounts.
    account_map : dict
        Maps account types to their corresponding QLabel widgets for labels.
    button_map : dict
        Maps button types to their corresponding QPushButton widgets.
    """

    
    horizon_expanded = True # Track the state of the horizon panel for animation
    goal_request = Signal(bool)

    def on_start(self, flag):
        print("Header received start:", flag)
    
    
    
    def __init__(self, data_manager = None, current_datetime = None):

        super().__init__()

        # font_id = QFontDatabase.addApplicationFont(r"fin_app\core\fonts\Lora-VariableFont_wght.ttf")
        # font_families = QFontDatabase.applicationFontFamilies(font_id)


        
        # >>>>>>>>>>>>>>>>>>>>>>>>>>> Daata Stream Instance <<<<<<<<<<<<<<<<<<<<<<<<<<<
        print(f"SKYLINE CREATED: {id(self)}")  # Print memory address
        self.data_stream = data_manager if data_manager else None ## data manager instance for data access and notifications
        self.logo = QLabel()
        pix = QPixmap("dreamscape_emblem_edgefade.png")

        self.logo.setPixmap(pix.scaled(110, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        self.logolayout = QVBoxLayout()
        self.logoframe = QFrame()
        self.logoframe.setLayout(self.logolayout)
        self.logolayout.addWidget(self.logo)
        self.logolayout.setAlignment(Qt.AlignCenter)
    


        # <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<

        self.data_stream.active.connect(self.on_start) 

        self.skyline_layout = QVBoxLayout() # layout for the entire page
        self.horizon_frame = HorizonWindow() # Class import from horizon.py, dropdown forecast panel
        self.header_frame = QWidget() # container for the header layout, account labels   
        self.header_layout = QHBoxLayout() # layout for the header frame
        self.forecast_button_layout = QHBoxLayout() # layout for the forecast button
        self.analyst_panel_widget = QWidget() # container for the analyst panel layout
        self.balance_widget = QFrame() #  container for the balance layout to display amounts
        self.balance_layout = QHBoxLayout() # layout for the sky widget to hold the balance layout  
        self.balance_card_layout = QGridLayout() # layout for the balance frame
        self.test_layout = QStackedLayout() # test layout for debugging
        self.notifcation_panel = QFrame()
        self.notifcation_panel_layout = QVBoxLayout()
        self.planning_layout=QHBoxLayout()
        self.planning_grid = QGridLayout()
        self.goal_stack = QStackedLayout()
        self.full_horizon_height = self.horizon_frame.sizeHint().height() ## full height of the horizon frame 

        self.animation = QPropertyAnimation(self.horizon_frame, b"geometry")
        self.animation.setDuration(400)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)

    
        self.header_frame.setLayout(self.header_layout) ## set header frame layout for notifications and labels
        self.balance_widget.setLayout(self.balance_layout) ## set sky widget for account cards 
        self.balance_widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.balance_layout.setContentsMargins(5, 5, 5, 5)
        self.balance_layout.setSpacing(25)
        self.setObjectName("sky_widget")
        self.setStyleSheet("""
    QFrame#sky_widget {   
        background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #4e5481, stop:1 transparent);
        border-bottom: 2px ridge #337988;
  } """)
        
#qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #7a78ee, stop:1 white)       

        self.spending_Entry_font = QFont()
        self.spending_Entry_font.setFamily("Inter")
        self.spending_Entry_font.setPointSize(24)
        # self.spending_Entry_font.setWeight('Bold')
        

        self.spending_entry_expeand = QPushButton(">")
        self.spending_entry_expeand.clicked.connect(lambda : self.slide_out_goal_entry(True))


        self.progress=GoalProgress(self.data_stream)
    
        self.user_entry_container = QWidget()
        self.user_entry_container.setFixedHeight(150)
        self.user_entry_layout = QHBoxLayout()
        self.user_entry_container.setLayout(self.user_entry_layout)
        
        # self.balance_layout.addWidget(self.logoframe)
        self.balance_layout.addLayout(self.balance_card_layout)
        self.balance_layout.addLayout(self.planning_grid)
        # self.logo.setStyleSheet("QLabel {border: 5px outset #000000; border-radius: 10px;}")
        # self.logoframe.setStyleSheet("""QFrame {border: 8px inset #000000; background: transparent; border-radius:10px;}""")
        # self.logoframe.setFrameShape(QFrame.StyledPanel)
        # self.logoframe.setFrameShadow(QFrame.Raised)
        # self.logoframe.setLineWidth(1)
        
        # self.balance_layout.addWidget(self.user_entry_container, 1)

        self.balance_layout.addStretch()
        self.header_frame.setStyleSheet("""
            background-color: #4682b4;
            border: 0px;
        """)


        self.horizon_layout = QHBoxLayout()
        
        # self.skyline_layout.addWidget(self.header_frame)
        self.skyline_layout.addWidget(self.balance_widget)
        self.skyline_layout.addStretch()
        self.setLayout(self.skyline_layout)
        self.data_stream.notification.connect(self.receive_notification)




    def set_goal(self, folder:dict = None):
        print("Setting goal data in skyline...")
        folder = folder if folder else self.data_stream.file_manager.file_cabinet.budget_folder.get('goals', [])
        print(folder)
        
        goal_amounts = []
        self.goal_widget = QFrame()
        self.goal_widget.setLayout(self.goal_stack)
        try:
            if folder:
                amount = ''
                # if self.data_stream.file_manager.file_cabinet.budget_folder['monthly_goal']:
                    # goal_data = self.data_stream.file_manager.file_cabinet.budget_folder['monthly_goal']
                
                # goal_data = folder.get('monthly_goal', {})
                for item in folder:
                    goal_amounts.append(float(item.get('amount', 0)))
                
                goal_total = sum(goal_amounts)

                amount = folder[0].get('amount', 0)

                card = QFrame()
                goal_layout = QHBoxLayout()
                card.setLayout(goal_layout)                             


                card.setObjectName("GoalCard")
                card.setStyleSheet("""
        #GoalCard {
            background-color: transparent;
                                    padding: 2px; margin: 3px;}""")


                self.moon_test_frame = QFrame()
                self.moon_test_layout = QVBoxLayout()
                self.moon_test_frame.setLayout(self.moon_test_layout)

                self.moon_test_frame.setObjectName("MoonTestFrame")
        #         self.moon_test_frame.setStyleSheet("""
        # #MoonTestFrame { border: 4px outset #d1d1d1; border-radius: 10px; background-color: transparent; padding: 2px; margin: 3px;}""")
                # self.moon_test_layout.addWidget(self.progress.canvass if self.progress.canvass else QLabel("No progress data available"), Qt.AlignCenter)

                container = QVBoxLayout()
                # card.setLayout(container) ## card to hold label and amount
                card.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
                # container.setAlignment(Qt.AlignBottom)
                
                
                goal_orb = MoonOrb(diameter=30)
                goal_orb.setPercent(float("87.25")/float(amount) if goal_total > 0 else 0)
                goal_orb.setLitColor(QColor("#e18f2b"))

                # goal_layout.addWidget(goal_orb, Qt.AlignTop)
                goal_layout.addLayout(container, 1)
                # goal_layout.addWidget(self.progress.canvass, Qt.AlignBottom)
                label = QLabel(f"{folder[0].get('category', 'Unknown').replace('_', ' ').title()} Goal")
                label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                label.setStyleSheet("""
                        QLabel {
                                    background: transparent;
                            font-size: 22px;
                            font-weight: bold;
                            font-family: 'Cabin';
                            color: #d1d1d1;

                            }
            
                    """)


                # self.set_label_style(label)
                goal = float(amount)
                value = QLabel(f"$123.00/{goal:,.2f}")
                value.setAlignment(Qt.AlignLeft)
                value.setStyleSheet("""
                QLabel {
                             background: transparent;
                    font-size: 22px;
                    font-weight: bold;
                    font-family: Space Mono;
                    color: gold;
       
                    }
    
            """)
    



                # self.set_amount_style(value)
                container.addWidget(label)
                container.addWidget(value)
                self.goal_stack.addWidget(card)
                self.goal_widget.setLayout(self.goal_stack)

                self.planning_grid.addWidget(self.goal_widget, 0, 2)
                self.planning_grid.addWidget(goal_orb, 0, 1, Qt.AlignCenter)
                self.planning_grid.setColumnStretch(1, 3)
                self.planning_grid.setColumnStretch(2, 3)
                self.planning_grid.setColumnStretch(0, 1)
                # container.setAlignment(Qt.AlignCenter)
            else:
                no_data_label = QLabel("No goal data available")
                no_data_label.setAlignment(Qt.AlignCenter)
                self.planning_grid.addWidget(no_data_label, 0, 2)
        except Exception as e:
            error_label = QLabel(f"Error loading goal data: {str(e)}")
            print(f"Error in set_goal: {str(e)}")
            error_label.setAlignment(Qt.AlignCenter)
            self.planning_grid.addWidget(error_label, 0, 2)


    def set_header_content(self):
        """Sets up the header content with account balances and labels."""
        account_balances = self.data_stream.get_account_balances() if self.data_stream else {}
        try:
            if account_balances:
                for i, (name, amount) in enumerate(account_balances.items(), start = 0):
                    card = QFrame()
                    container = QVBoxLayout()
                    card.setObjectName("BalanceCard")
                    card.setStyleSheet("""
            #BalanceCard {
        background-color: transparent;padding: 1px; margin: 1px;}""")
                    card.setLayout(container) ## card to hold label and amount
                    card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
                    container.setAlignment(Qt.AlignCenter)
                    
                    label = QLabel(name.replace('_', ' ').title())
                    label.setAlignment(Qt.AlignCenter)
                    self.set_label_style(label)
                    value = QLabel(f"${amount:,.2f}")
                    value.setAlignment(Qt.AlignCenter)

                    
                    self.set_amount_style(value)
                    container.addWidget(label)
                    container.addWidget(value)
                    # self.progress.canvass.setMinimumWidth(200)
                    self.balance_card_layout.addWidget(card, 0, i)
                    container.setAlignment(Qt.AlignCenter)
            else:
                no_data_label = QLabel("No account data available")
                no_data_label.setAlignment(Qt.AlignCenter)
                self.balance_card_layout.addWidget(no_data_label, 0, 0)
        except Exception as e:
            error_label = QLabel(f"Error loading account data: {str(e)}")
            print(f"Error in set_header_content: {str(e)}")
            error_label.setAlignment(Qt.AlignCenter)
            self.balance_card_layout.addWidget(error_label, 0, 0)
        self.set_goal()
        # self.header_layout.addStretch()
        self.header_frame.setMinimumHeight(4)
        self.header_frame.setFixedHeight(4)      
        self.balance_layout.addStretch()
        self.balance_layout.addWidget(self.horizon_frame) ## add horizon frame to balance layout
        self.balance_layout.addWidget(self.horizon_frame)


    def set_frame_style(self, frame):
        """Sets the style for a given QFrame."""
        frame.setStyleSheet("""
            QFrame {
                background: transparent;
            }
        """)   
    
    
    
    def set_label_style(self, label):
        """Sets the style for a given QLabel."""
        label.setStyleSheet("""
                QLabel {
                            background: transparent;
                    font-size: 22px;
                    font-weight: bold;
                    font-family: 'Cabin';
                    color: #d1d1d1;

                    }
    
            """)
        #337988
    def set_amount_style(self, amount):
        """Sets the style for a given QLabel amount."""
        amount.setStyleSheet("""
                QLabel {
                             background: transparent;
                    font-size: 22px;
                    font-weight: bold;
                    font-family: Space Mono;
                    color: gold;
       
                    }
    
            """)
    



    def toggle_header(self):
        """
        Toggle the forecast dropdown window to show balances and updates.
        """
        self.animation.stop()
        current_geometry = self.horizon_frame.geometry()
        
        if self.horizon_expanded:
            print("The horiczon frame is expanded.....")
            start_geometry = current_geometry
            end_geometry = QRect(current_geometry.x(), current_geometry.y(), 
                            current_geometry.width(), 0)
        else:
            start_geometry = current_geometry
            end_geometry = QRect(current_geometry.x(), current_geometry.y(), 
                            current_geometry.width(), self.full_horizon_height)
        
        self.animation.setStartValue(start_geometry)
        self.animation.setEndValue(end_geometry)
        self.animation.start()
        self.horizon_expanded = not self.horizon_expanded

    def receive_notification(self, notification):
        self.toggle_header()        
        QTimer.singleShot(10, lambda: self.horizon_frame.set_notificatons(notification))
        QTimer.singleShot(10, lambda: self.toggle_header())


    def _construct_status(self):

        self.obligations_indicator = QFrame()
        self.obligations_indicator.setStyleSheet("""
            QFrame {
                border: 2px solid #235aa0;
                border-radius: 10px;} """)
        self.obligations_indicator.setFixedSize(20, 20)
        self.obligations_indicator.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        self.obligations_indicator.setToolTip("Obligations Indicator: Green indicates you are current on your bills.")

        self.spending_indicator = QFrame()
        self.spending_indicator.setStyleSheet("""
            QFrame {
                border: 2px solid #235aa0;
                border-radius: 10px;} """)
        self.spending_indicator.setFixedSize(20, 20)
        self.spending_indicator.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        self.spending_indicator.setToolTip("Spending Indicator: Green indicates you are within your budget.")


from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QPainter, QPainterPath, QColor
from PySide6.QtWidgets import QWidget


class LevelOrb(QWidget):
    """Circle that fills bottom-to-top, like a level rising in a vessel.
    Use for health-style indicators (bills, spending, etc.).
    """

    def __init__(self, diameter=20, parent=None):
        super().__init__(parent)
        self._diameter = diameter
        self._percent = 1.0  # 0.0 - 1.0
        self._fill_color = QColor("#BA7517")  # amber
        self._track_color = QColor(120, 120, 120, 60)
        self.setFixedSize(diameter, diameter)

    def setPercent(self, value: float):
        self._percent = max(0.0, min(1.0, value))
        self.update()

    def setFillColor(self, color: QColor):
        self._fill_color = color
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        rect = QRectF(0, 0, self._diameter, self._diameter)
        circle_path = QPainterPath()
        circle_path.addEllipse(rect)

        painter.setPen(Qt.NoPen)
        painter.setBrush(self._track_color)
        painter.drawPath(circle_path)

        painter.setClipPath(circle_path)
        fill_height = self._diameter * self._percent
        fill_rect = QRectF(0, self._diameter - fill_height, self._diameter, fill_height)
        painter.setBrush(self._fill_color)
        painter.drawRect(fill_rect)





class MoonOrb(QWidget):
    """Circle that fills like a moon phase, waxing left-to-right.
    Use for the goal card.

    Important: shadow_color must match whatever surface this widget sits on
    (the card/panel background), not a transparent value -- Qt paints a real
    circle here rather than compositing a cutout, so the illusion only works
    if the "shadow" color is an exact match to the background behind it.
    """

    def __init__(self, diameter=30, parent=None):
        super().__init__(parent)
        self._diameter = diameter
        self._percent = 0.35  # 0.0 (new) - 1.0 (full)
        self._lit_color = QColor("#F8E599")
        # self._shadow_color = QColor(f"qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #4e5481, stop:1 transparent)")

        self._shadow_color = QColor("#392B63")  # set to match your card background
        #08107A
        # self._shadow_color.setAlpha(255)  # ensure it's opaque
        self.setFixedSize(diameter, diameter)

    def setPercent(self, value: float):
        self._percent = max(0.0, min(1.0, value))
        self.update()

    def setLitColor(self, color: QColor):
        self._lit_color = color
        self.update()

    def setShadowColor(self, color: QColor):
        self._shadow_color = color
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        d = self._diameter

        lit_path = QPainterPath()
        lit_path.addEllipse(QRectF(0, 0, d, d))

        painter.setPen(Qt.NoPen)
        painter.setBrush(self._lit_color)
        painter.drawPath(lit_path)

        # shadow circle slides across the lit circle as percent rises;
        # tune the 1.5 multiplier to taste for how fast it waxes
        # shift = d * (1.5 - self._percent * 1.5)
        shift = d * (1.5 * self._percent)
        shadow_path = QPainterPath()
        shadow_path.addEllipse(QRectF(shift, 0, d, d))

        painter.setBrush(self._shadow_color)
        painter.drawPath(shadow_path)