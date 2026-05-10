from PySide6.QtWidgets import QWidget
from app.gui.office import Office  
from app.gui.library import Library  
from app.gui.living_room import LivingRoom 

class PageManager:
    """
    Class setup for creating tha application page set up. All pages in the system are sttored here
    
    """
    def __init__(self, system_records, data, pages, comm):
        """ 
        initizalization of page manager class

        Attributes
        ---------
        self.files : QWidget
            file_manager page
        self.transactions : QWidget
            transaction library page
        self.home_widget : QWidget
            home page 
        self.pages : list
            sttores pages in a list
        self.controller : dict
            page controller dictionary for page access
        self.system_records : class
            system records class for file management
        self.file_manager : class
            ledger class for transaction and account managemnt
        self.data_stream : class
            data manager class for data handling and notification stream


        Parameters
        ---------
        system records : class
            jsytem record class initialized inside each page

        Methods
        ------
        map pages : dict
            creates a page dictionary for reference
        
        
        """
        self.controller = pages ## page dictionary for controller access
    
        self.library = Library(system_records, data, self.controller, comm)
        self.living_room = LivingRoom(system_records, data, self.controller, comm) 
        self.office = Office(system_records, data, self.controller, comm) 
    
        self.generate_registry() ## for controller access
        

        print("Pages initialized")
        print(self.controller)

    
    def map_pages(self):
        """Maps the pages into a list for the stacked widget"""
        self.pages = [
            self.living_room,
            self.office,
            self.library
        ]
    def generate_registry(self):
        """Generates a page registry for controller access"""
        for name, page in self.__dict__.items():
            if isinstance(page, QWidget):
                self.controller[name] = page 