import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QLabel, QLineEdit, QPushButton, QStackedWidget, QHBoxLayout)
from PySide6.QtCore import (Qt, QPropertyAnimation, QRect, Property, QEasingCurve, QUrl)
from PySide6.QtGui import QPainter, QColor, QPen, QDoubleValidator
from PySide6.QtMultimedia import QSoundEffect



class PulsingBeacon(QWidget):
    """A custom widget that creates a pulsing animation over a target widget."""
    def __init__(self, target_widget, gesture, parent=None):
        super().__init__(parent)
        duration = 1000
        start = 0
        end =40
        loop = 2        
        self.target = target_widget
        rad = 0

        if gesture == "continuous":
            duration = 1200
            start = 0
            end =40
            loop = -1        
            self.target = target_widget
            rad = 0
        # if self.c  == "orientation":
        #     duration = 7000
        #     start = 5
        #     end = 200
        #     loop = -1
        #     rad = 100
  

        self.setAttribute(Qt.WA_TransparentForMouseEvents) # Let clicks pass through
        self.setStyleSheet("background: transparent;")
        self._radius = rad
        # self.owner = parent if parent else None
        # Setup the animation
        self.anim = QPropertyAnimation(self, b"radius")
        self.anim.setDuration(duration)
        self.anim.setStartValue(start)
        self.anim.setEndValue(end)
        self.anim.setEasingCurve(QEasingCurve.Linear) #InOutSine
        self.anim.setLoopCount(loop) # Loop indefinitely

    def formulate_gesture(self, urgency):
        # if package.Urgency == Urgency.Sensitve:
            # differnet radius, timeing, etc, pass to the a diff funciton?
            if urgency == 'orientation':
                return True

        # self.reposition()

    # def environment_indicator(self, location:str):


    def reposition(self):
        """Aligns the beacon to the edge of the target widget."""
        if self.target:
            geo = self.target.geometry()


            # self.setGeometry(geo.x()*2 - 90, reference.height() + (geo.height() / 2) + 75, 100, 100)
            self.setGeometry(geo.width() - geo.height()*2 , geo.height() +400, 100, 100)
            # self.setGeometry(geo.width() + reference.width(), geo.y()*2 - 15, 500, 500)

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
        opacity = max(0, 125 - int((self._radius / 80) * 80))
        color = QColor(200, 199, 231, opacity) # Blue pulsing color
        # 252, 239, 145 ( rgb (252, 239, 145) 
        painter.setBrush(color)
        painter.setPen(Qt.NoPen)
        # Draw from the center of this widget
        painter.drawEllipse(40- self._radius, 40 - self._radius, 
                            self._radius * 2, self._radius * 2)

        # cx = self.width() // 2
        # cy = self.height() // 2
        # painter.drawEllipse(cx - self._radius, cy - self._radius,
        #                     self._radius * 2, self._radius * 2)
    def start(self):
        self.show()
        self.anim.start()

    def stop(self):
        self.anim.stop()
        self.hide()

    # def _gesture(self):            
    #     self.anim = QVariantAnimation()
    #     self.anim.setStartValue(QColor("#1a1a4e"))   # dim blue
    #     self.anim.setEndValue(QColor("#4a90d9"))     # bright blue
    #     self.anim.setDuration(400)
    #     self.anim.setLoopCount(2)  # pulse twice then stop
    #     self.anim.setEasingCurve(QEasingCurve.InOutSine)

    #     self.anim.valueChanged.connect(lambda color: 
    #         self.entry.setStyleSheet(f"border: 2px solid {color.name()};")
    #     )

    #     self.anim.start()