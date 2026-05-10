import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QSplitter, QTextEdit, QListWidget, QVBoxLayout
)
from PySide6.QtCore import Qt


# def main():
#     app = QApplication(sys.argv)

#     # Main window widget
#     window = QWidget()
#     window.setWindowTitle("PySide6 QSplitter Example")
#     window.resize(600, 400)

#     # Create widgets to put inside the splitter
#     text_edit = QTextEdit()
#     text_edit.setPlaceholderText("Type something here...")

#     list_widget = QListWidget()
#     list_widget.addItems(["Item 1", "Item 2", "Item 3", "Item 4"])

#     # Create a horizontal splitter
#     splitter = QSplitter(Qt.Horizontal)
#     splitter.addWidget(text_edit)
#     splitter.addWidget(list_widget)

#     # Optional: set initial sizes (pixels)
#     splitter.setSizes([300, 300])

#     # Layout
#     layout = QVBoxLayout(window)
#     layout.addWidget(splitter)

#     window.show()
#     sys.exit(app.exec())


# if __name__ == "__main__":
#     main()



import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QPushButton, QVBoxLayout,
    QDialog, QLabel, QLineEdit, QDialogButtonBox, QMessageBox
)
from PySide6.QtCore import Qt


# Custom dialog class
class InputDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Enter Your Name")
        self.setModal(True)  # Makes it block interaction with the main window

        # Widgets
        self.label = QLabel("Please enter your name:")
        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Type here...")

        # OK / Cancel buttons
        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self.accept)  # OK clicked
        self.button_box.rejected.connect(self.reject)  # Cancel clicked

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.input_field)
        layout.addWidget(self.button_box)
        self.setLayout(layout)

    def get_input(self):
        """Return the text entered by the user."""
        return self.input_field.text().strip()


# Main application window
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PySide6 Pop-up Example")
        self.resize(300, 150)

        # Button to trigger pop-up
        self.button = QPushButton("Open Pop-up")
        self.button.clicked.connect(self.show_popup)

        layout = QVBoxLayout()
        layout.addWidget(self.button)
        self.setLayout(layout)

    def show_popup(self):
        dialog = InputDialog(self)
        if dialog.exec() == QDialog.Accepted:
            name = dialog.get_input()
            if name:
                QMessageBox.information(self, "Hello", f"Hello, {name}!")
            else:
                QMessageBox.warning(self, "Warning", "You didn't enter a name.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
# How It Works
# InputDialog is a custom QDialog with:
# A label
# A text input field
# OK and Cancel buttons
# Modal Behavior: self.setModal(True) ensures the dialog blocks interaction with the main window until closed.
# Result Handling:
# exec() returns QDialog.Accepted if OK is clicked, QDialog.Rejected if Cancel is clicked.
# Main Window:
# Opens the dialog when the button is clicked.
# Shows a QMessageBox with the entered name or a warning if empty.
# ✅ This is fully functional — you can run it as-is, and it will pop up a dialog, take input, and respond accordingly.

# If you want, I can also show you a simpler one-line pop-up using just QMessageBox without creating a custom dialog.
# Do you want me to give you that minimal version too?

