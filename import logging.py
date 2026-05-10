import logging

logging.basicConfig(
    filename='dreamscape.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logging.error("Could not load database", exc_info=True)


import sys

def handle_exception(exc_type, exc_value, exc_traceback):
    logging.critical("Uncaught exception", exc_info=(exc_type, exc_value, exc_traceback))

sys.excepthook = handle_exception


# QMessageBox.critical(self, "Error", "Could not load your data. Please restart the app.")