from PySide6.QtCore import QObject

class SystemRequest(QObject):
    def __init__(self, data_stream = None):
        super().__init__()

        self.data_stream = data_stream if data_stream else None

        self.pending_data = None
        self.subject = None
        