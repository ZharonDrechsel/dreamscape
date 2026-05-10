## input levels
    # pages
    # paper type
    # color
    # urgency

# basic interiace with an entry point to enter the page numbers. 
# th paper type can be either a dropp down or list box. 
# the colors the same
# create an options panel that is hidden, and the user can select options
import tkinter as tk
from tkinter import ttk
import ordersi

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.geometry("400x400")
        

        

        self.pages = ttk.Label(self, text="# of Pages", font = ('Comic Sanz', 14))
        self.pages.grid(column=0, row = 0, pady=20, padx = (10, 10))
        self.page_entry = ttk.Entry(self, width=20)
        self.page_entry.grid(column=1, row=0, pady=20)
        
        self.page_type = ttk.Label(self, text='Paper Type', font = ('Comic Sanz', 14))
        self.page_type.grid(column=0, row=1, pady=20, padx = (10, 10)) 
        self.page_type_entry = ttk.Entry(self, name = 'test', width=20)
        self.page_type_entry.grid(column=1, row=1, pady=20)

        self.color = ttk.Label(self, text='Print Color', font = ('Comic Sanz', 14))
        self.color.grid(column=0, row=2, pady=20, padx = (10, 10)) 
        self.color_entry = ttk.Entry(self, width=20)
        self.color_entry.grid(column=1, row=2, pady=20)

        self.urgency = ttk.Label(self, text="Urgency", font = ('Comic Sanz', 14))
        self.urgency.grid(column=0, row=3, pady=20, padx = (10, 10)) 
        self.urgency_entry = ttk.Entry(self, width=20)
        self.urgency_entry.grid(column=1, row=3, pady=20)

        self.submit_button = ttk.Button(self, text="Submit", command=self.submit)
        self.submit_button.grid(column=0, row=4, columnspan=2, pady=20)
    def submit(self):
        pages = self.page_entry.get()
        paper_type = self.page_type_entry.get()
        color = self.color_entry.get()
        urgency = self.urgency_entry.get()

        orders = ordersi.saveEntry(pages, paper_type, color, urgency)
        # For demonstration, we will just print the values
        print(orders)

       # print(f"Pages: {pages}, Paper Type: {paper_type}, Color: {color}, Urgency: {urgency}")
        # Here you can add logic to handle the submitted data, like saving it or processing it further.

  



if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()

