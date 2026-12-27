from PySide6.QtCore import QObject, Signal

from dataclasses import dataclass

@dataclass
class CueState:
    cueId: str
    elementId: str
    severity: str
    state: str



class GestureManager(QObject):
    cueChanged = Signal(object)        # sends CueState
    pulseRequested = Signal(str)       # sends elementId

    def emitCondition(self, cueId, elementId, severity):
        cue = CueState(
            cueId=cueId,
            elementId=elementId,
            severity=severity,
            state="active"
        )
        self.cueChanged.emit(cue)
        self.pulseRequested.emit(elementId)

    def resolveCondition(self, cueId):
        cue = CueState(
            cueId=cueId,
            elementId="",
            severity="soft",
            state="resolved"
        )
        self.cueChanged.emit(cue)



from PySide6.QtWidgets import QLabel
from PySide6.QtCore import Slot, QPropertyAnimation, QRect

class GlowLabel(QLabel):
    def __init__(self, elementId, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.elementId = elementId
        self.setStyleSheet("background: #333; color: white; padding: 10px;")

    @Slot(object)
    def onCueChanged(self, cue):
        if cue.elementId != self.elementId:
            return

        if cue.state == "active":
            self.setStyleSheet("background: #884444; color: white; padding: 10px;")
        else:
            self.setStyleSheet("background: #333; color: white; padding: 10px;")

    @Slot(str)
    def onPulseRequested(self, elementId):
        if elementId != self.elementId:
            return

        anim = QPropertyAnimation(self, b"geometry")
        anim.setDuration(200)
        anim.setStartValue(self.geometry().adjusted(-5, -5, 5, 5))
        anim.setEndValue(self.geometry())
        anim.start()



from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton

app = QApplication([])

manager = GestureManager()

window = QWidget()
layout = QVBoxLayout(window)

label = GlowLabel("username", "Username Missing")
layout.addWidget(label)

# connect signals
manager.cueChanged.connect(label.onCueChanged)
manager.pulseRequested.connect(label.onPulseRequested)

# buttons to trigger conditions
btn_emit = QPushButton("Emit Condition")
btn_emit.clicked.connect(lambda: manager.emitCondition("c1", "username", "medium"))
layout.addWidget(btn_emit)

btn_resolve = QPushButton("Resolve Condition")
btn_resolve.clicked.connect(lambda: manager.resolveCondition("c1"))
layout.addWidget(btn_resolve)

window.show()
app.exec()
