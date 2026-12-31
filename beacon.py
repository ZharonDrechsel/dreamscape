import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QLabel, QLineEdit, QPushButton, QStackedWidget, QHBoxLayout)
from PySide6.QtCore import (Qt, QPropertyAnimation, QRect, Property, QEasingCurve, QUrl)
from PySide6.QtGui import QPainter, QColor, QPen, QDoubleValidator
from PySide6.QtMultimedia import QSoundEffect

class PulsingBeacon(QWidget):
    """A custom widget that creates a pulsing animation over a target widget."""
    def __init__(self, target_widget, parent=None):
        super().__init__(parent)
        self.target = target_widget
        self.setAttribute(Qt.WA_TransparentForMouseEvents) # Let clicks pass through
        self.setStyleSheet("background: transparent;")
        self._radius = 0
        
        # Setup the animation
        self.anim = QPropertyAnimation(self, b"radius")
        self.anim.setDuration(1500)
        self.anim.setStartValue(5)
        self.anim.setEndValue(30)
        self.anim.setEasingCurve(QEasingCurve.OutQuad)
        self.anim.setLoopCount(-1) # Loop indefinitely
        
        self.reposition()

    def reposition(self):
        """Aligns the beacon to the edge of the target widget."""
        if self.target and self.target.parent():
            geo = self.target.geometry()
            # Place beacon near the top-right of the target input
            self.setGeometry(geo.x() + geo.width() - 15, geo.y() - 15, 60, 60)

    # Property required for QPropertyAnimation to modify the purely visual radius
    def get_radius(self):
        return self._radius

    def set_radius(self, r):
        self._radius = r
        self.update() # Trigger a repaint

    radius = Property(float, get_radius, set_radius)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Calculate opacity based on radius to make it fade as it expands
        opacity = max(0, 255 - int((self._radius / 30) * 255))
        color = QColor(0, 120, 215, opacity) # Blue pulsing color
        
        painter.setBrush(color)
        painter.setPen(Qt.NoPen)
        # Draw from the center of this widget
        painter.drawEllipse(30 - self._radius, 30 - self._radius, 
                            self._radius * 2, self._radius * 2)

    def start(self):
        self.show()
        self.anim.start()

    def stop(self):
        self.anim.stop()
        self.hide()


class BudgetOnboardingFlow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Budget AI - Welcome")
        self.setFixedSize(600, 450)
        
        # Setup Sound (Requires a valid .wav file path)
        self.success_sound = QSoundEffect()
        self.success_sound.setSource(QUrl.fromLocalFile("success_chime.wav"))
        self.success_sound.setVolume(0.5)

        # Main Layout using QStackedWidget for wizard-like navigation
        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.setup_welcome_page()
        self.setup_account_page()
        
        self.beacon = None

    def setup_welcome_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        
        title = QLabel("Welcome to Budget AI")
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 20px;")
        title.setAlignment(Qt.AlignCenter)
        
        desc = QLabel("Let's set up your primary account so our NLP engine\n"
                      "can start categorizing your expenses automatically.")
        desc.setAlignment(Qt.AlignCenter)
        desc.setStyleSheet("font-size: 14px; color: #555;")
        
        self.start_btn = QPushButton("Let's Go!")
        self.start_btn.setFixedSize(150, 40)
        self.start_btn.setStyleSheet("background-color: #0078D7; color: white; border-radius: 5px;")
        self.start_btn.clicked.connect(self.go_to_account_setup)
        
        layout.addStretch()
        layout.addWidget(title)
        layout.addWidget(desc)
        layout.addWidget(self.start_btn, alignment=Qt.AlignCenter)
        layout.addStretch()
        
        self.stack.addWidget(page)

    def setup_account_page(self):
        self.account_page = QWidget()
        layout = QVBoxLayout(self.account_page)
        layout.setAlignment(Qt.AlignCenter)
        
        title = QLabel("Step 1: Primary Account")
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        
        # Account Name Input
        self.account_name_input = QLineEdit()
        self.account_name_input.setPlaceholderText("e.g., Main Checking")
        self.account_name_input.setAccessibleName("Account Name Input")
        self.account_name_input.setFixedSize(300, 35)
        
        # Starting Balance Input (Restricted to doubles/decimals)
        self.balance_input = QLineEdit()
        self.balance_input.setPlaceholderText("Starting Balance (e.g., 1500.00)")
        self.balance_input.setAccessibleName("Starting Balance Input")
        self.balance_input.setValidator(QDoubleValidator(0.00, 9999999.99, 2))
        self.balance_input.setFixedSize(300, 35)
        
        self.save_btn = QPushButton("Save & Continue")
        self.save_btn.setFixedSize(150, 40)
        self.save_btn.setStyleSheet("background-color: #28A745; color: white; border-radius: 5px;")
        self.save_btn.clicked.connect(self.complete_onboarding)
        
        layout.addWidget(title, alignment=Qt.AlignCenter)
        layout.addSpacing(20)
        layout.addWidget(QLabel("What should we call this account?"))
        layout.addWidget(self.account_name_input)
        layout.addSpacing(15)
        layout.addWidget(QLabel("Current available balance?"))
        layout.addWidget(self.balance_input)
        layout.addSpacing(30)
        layout.addWidget(self.save_btn, alignment=Qt.AlignCenter)
        
        self.stack.addWidget(self.account_page)

    def go_to_account_setup(self):
        # Trigger subtle sound on navigation
        if self.success_sound.status() == QSoundEffect.Ready:
            self.success_sound.play()
            
        self.stack.setCurrentIndex(1)
        
        # Initialize and attach the UI Beacon to the first critical input
        if not self.beacon:
            # Re-parenting to account_page so it draws over it
            self.beacon = PulsingBeacon(self.account_name_input, self.account_page) 
        
        self.beacon.reposition()
        self.beacon.start()
        
        # Stop beacon once the user starts typing to remove visual clutter
        self.account_name_input.textChanged.connect(self.beacon.stop)

    def complete_onboarding(self):
        if not self.account_name_input.text() or not self.balance_input.text():
            # In a full app, show a gentle tooltip/warning here
            return
            
        print(f"Data ready for NLP Context: {self.account_name_input.text()} - ${self.balance_input.text()}")
        if self.success_sound.status() == QSoundEffect.Ready:
            self.success_sound.play()
            
        self.close() # End of wizard logic

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Global stylesheet for accessibility (high contrast text, focus states)
    app.setStyleSheet("""
        QLabel { color: #222; }
        QLineEdit { padding: 5px; border: 1px solid #ccc; border-radius: 3px; }
        QLineEdit:focus { border: 2px solid #0078D7; }
        QPushButton:hover { opacity: 0.9; margin-top: 1px; }
    """)
    
    window = BudgetOnboardingFlow()
    window.show()
    sys.exit(app.exec())
