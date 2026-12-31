import seaborn as sns
from datetime import date, datetime


import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib import font_manager
import calendar



# class CashFlowGraph:
#     def __init__(self, income_total, expense_total, data):
#         self.income_total = income_total
#         self.expense_total = expense_total
#         self.canvass = None
#         self.data = data
#         self.create_revenue_graph()

#     def create_revenue_graph(self):
#         print("The revenue graaph is being called")
#         # Get the current date and time
#         now = datetime.today()
#         endline = self.get_next_row(self.projected_income_widget)
#         if not endline:
#             pass

#         month_name = now.strftime("%B")
#         income = self.income_total
#         expenses = self.query_monthly_expenses()

#         y_labels = ['Income', 'Expenses']
#         x_labels = [income, expenses]

#         # Create a figure for the plot
#         fig, ax = plt.subplots(figsize=(6, 3))

#         # Create horizontal bar chart
#         sns.barplot(x=x_labels, y=y_labels, hue=y_labels, palette=['green', 'red'], height = .5, ax=ax, edgecolor=None, legend=False)
#         plt.ylim(5, -.5)
#         custom_font = font_manager.FontProperties(family="Arial", size=11, weight="bold")
#         # Apply custom font to y-axis labels
#         ax.set_yticks(range(len(y_labels)))
#         ax.set_yticklabels(y_labels, fontproperties=custom_font)

#         # Add labels inside the bars
#         # for bar, label in zip(y_labels, x_labels):
#         #     plt.text(bar.get_width() / 2, bar.get_y() + bar.get_height() / 2,
#         #      label, ha='center', va='center', color='white', fontsize=12)

#         # Add labels and title
#         ax.set_xlabel('Amount ($)', color='steelblue')
#         ax.set_ylabel('Category', color='steelblue')
#         ax.set_title('Current Income vs Total Expenses', color='steelblue', fontsize = 18)#, font = ('Arial', 18, 'bold'))
        
#         # adjust spines and set spine colors
#         ax.spines['top'].set_color('#1C1C1C')
#         ax.spines['right'].set_color('#1C1C1C')
#         ax.spines['left'].set_color('#1C1C1C')
#         ax.spines['bottom'].set_color('#1C1C1C')


#         ax.set_yticks([i - 0.1 for i in range(len(y_labels))])  # Move ticks down slightly
#         ax.set_yticklabels(y_labels)  # Set y-ticks to be the labels
#         ax.tick_params(axis='x', colors='white')  # Change the color of x-axis ticks
#         ax.tick_params(axis='y', colors='white')      

#         # adjust the position of the bottome spline to move it up
#         plt.gca().spines['bottom'].set_position(('outward', -90)) 

#         # Create a canvas and add the plot to it
#         canvas = FigureCanvasTkAgg(fig)
#         canvas.draw()
#         canvas.get_tk_widget().grid(row =1, column=0, columnspan=3, padx = 25, pady=10, sticky='w')
#         ax.set_facecolor("#1C1C1C")
#         fig.patch.set_facecolor("#1C1C1C")
#         fig.subplots_adjust(left=0.12, right=0.9, top=0.9, bottom=0.1)
#         ax.margins(y=0.1)  # Reduce marg    ins around the plot
#         self.canvass = canvas

#         # returns the legth of a simple widget
#     def get_next_row(self, widget):
#         next_row = len(widget)
#         return next_row
    

class FixedCategoryGraph:
    def __init__(self, income_total, expense_total, data):
        self.income_total = income_total
        self.expense_total = expense_total
        self.canvass = None
        self.data = data
        self.create_revenue_graph()

    def create_revenue_graph(self):
        print("The revenue graaph is being called")
        # Get the current date and time
        now = datetime.today()
        # endline = self.get_next_row(self.projected_income_widget)
        # if not endline:
        #     pass

        month_name = now.strftime("%B")
        income = self.income_total
        expenses = self.expense_total

        y_labels = ['Income', 'Expenses']
        x_labels = [income, expenses]

        # Create a figure for the plot
        fig, ax = plt.subplots(figsize=(6, 3))

        # Create horizontal bar chart
        sns.barplot(x=x_labels, y=y_labels, hue=y_labels, palette=['green', 'red'], height = .5, ax=ax, edgecolor=None, legend=False)
        plt.ylim(5, -.5)
        custom_font = font_manager.FontProperties(family="Arial", size=11, weight="bold")
        # Apply custom font to y-axis labels
        ax.set_yticks(range(len(y_labels)))
        ax.set_yticklabels(y_labels, fontproperties=custom_font)

        # Add labels inside the bars
        # for bar, label in zip(y_labels, x_labels):
        #     plt.text(bar.get_width() / 2, bar.get_y() + bar.get_height() / 2,
        #      label, ha='center', va='center', color='white', fontsize=12)

        # Add labels and title
        ax.set_xlabel('Amount ($)', color='steelblue')
        ax.set_ylabel('Category', color='steelblue')
        ax.set_title('Current Income vs Total Expenses', color='steelblue', fontsize = 18)#, font = ('Arial', 18, 'bold'))
        
        # adjust spines and set spine colors
        ax.spines['top'].set_color('#1C1C1C')
        ax.spines['right'].set_color('#1C1C1C')
        ax.spines['left'].set_color('#1C1C1C')
        ax.spines['bottom'].set_color('#1C1C1C')


        ax.set_yticks([i - 0.1 for i in range(len(y_labels))])  # Move ticks down slightly
        ax.set_yticklabels(y_labels)  # Set y-ticks to be the labels
        ax.tick_params(axis='x', colors='white')  # Change the color of x-axis ticks
        ax.tick_params(axis='y', colors='white')      

        # adjust the position of the bottome spline to move it up
        plt.gca().spines['bottom'].set_position(('outward', -90)) 

        # Create a canvas and add the plot to it
        canvas = FigureCanvasTkAgg(fig)
        canvas.draw()
        # canvas.get_tk_widget().grid(row =1, column=0, columnspan=3, padx = 25, pady=10, sticky='w')
        ax.set_facecolor("#1C1C1C")
        fig.patch.set_facecolor("#1C1C1C")
        fig.subplots_adjust(left=0.12, right=0.9, top=0.9, bottom=0.1)
        ax.margins(y=0.1)  # Reduce marg    ins around the plot
        self.canvass = canvas

        # returns the legth of a simple widget
    # def get_next_row(self, widget):
    #     next_row = len(widget)
    #     return next_row