import sys
from PySide6.QtWidgets import QApplication,  QVBoxLayout, QWidget, QBoxLayout, QHBoxLayout
from PySide6.QtWidgets import QStackedWidget, QPushButton, QLabel
from PySide6.QtCore import Qt, Slot, Signal
from log_in import SignIn, Signal


# class Test(QWidget):
#     def __init__(self):
#         super().__init__()

#         my_widget = QStackedWidget()

#         page1 = QWidget()
#         page2 = QWidget()
#         page3 = QWidget()

#         button1 = QPushButton("page 1")
#         button2 = QPushButton("page2")
#         my_widget.addWidget(button1)
#         my_widget.addWidget(button2)
#         layout = QHBoxLayout()
#         layout.addWidget(my_widget)
#         self.setLayout(layout)

class Test(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(100, 100, 1500, 820)
        my_widget = QStackedWidget()
        app = SignIn()
        # Page 1 setup
        main_layout = QVBoxLayout()
        button1 = QPushButton("Page 1 Button")
        button2 = QPushButton("Page 2 Button")
        button_layout = QHBoxLayout()
        button_layout.addWidget(button1)
        button_layout.addWidget(button2)

        button_layout.addStretch()
        main_layout.addLayout(button_layout)
        frame_layout = QVBoxLayout()
        #test_label = QLabel("this is a test")
        frame_layout.addWidget(app)
        main_layout.addLayout(frame_layout)
        self.setLayout(main_layout)

     
      
        # # Show page 1 initially
        # my_widget.setCurrentIndex(0)

        # main_layout = QVBoxLayout(self)
        # main_layout.addWidget(my_widget)



if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = Test()
    main_window.setWindowTitle("DrecTech Financial Development")
    #main_window.setGeometry(100, 100, 1900, 1080)
    main_window.show()
    sys.exit(app.exec())
