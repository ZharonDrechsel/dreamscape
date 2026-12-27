import seaborn as sns
from datetime import date, datetime

from PySide6.QtCore import QObject, Signal
from PySide6.QtWidgets import QLabel

import matplotlib.pyplot as plt
# from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg

from matplotlib import font_manager
import calendar
from ...accounting import queries as query
from PySide6.QtWidgets import QProgressBar
from ...accounting import queries as q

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
    

class FixedCategoryGraph(QObject):

  
    def __init__(self, income_total, expense_total):
        self.income_total = income_total
        self.expense_total = expense_total
        self.canvass = None
       
        self.create_revenue_graph()

    def create_revenue_graph(self):
        print("The revenue graaph is being called")
        # Get the current date and time
        now = datetime.today()
        # endline = self.get_next_row(self.projected_income_widget)
        # if not endline:
        #     pass
        # if not self.income_total and not self.expense_total:
        #     self.canvass = QLabel("No Cash Flow").setStyleSheet("font-family: Inter; font-size: 22px; color: #4682b4; ")
        #     return
        month_name = now.strftime("%B")
        income = self.income_total
        expenses = self.expense_total

        y_labels = ['Income', 'Expenses']
        x_labels = [income, expenses]

        # Create a figure for the plot
        fig, ax = plt.subplots(figsize=(2, 2))
        # fig.clear(fu()
        # Create horizontal bar chart
        sns.barplot(x=x_labels, y=y_labels, hue=y_labels, palette=['green', 'red'], height = .5, ax=ax, edgecolor=None, legend=False)
        plt.ylim(5, -.5)
        custom_font = font_manager.FontProperties(family="Arial", size=11, weight="bold")
        # Apply custom font to y-axis labels
        ax.set_yticks(range(len(y_labels)))
        ax.set_yticklabels(y_labels, fontproperties=custom_font, color = '#D1D1D1')

        # Add labels inside the bars
        # for bar, label in zip(y_labels, x_labels):
        #     plt.text(bar.get_width() / 2, bar.get_y() + bar.get_height() / 2,
        #      label, ha='center', va='center', color='white', fontsize=12)

        # Add labels and title
        # ax.set_xlabel('Amount ($)', color='steelblue')
        # ax.set_ylabel('Category', color='steelblue')
        # ax.set_title('Current Income vs Total Expenses', color='steelblue', fontsize = 18)#, font = ('Arial', 18, 'bold'))
        
        # # adjust spines and set spine colors
        # ax.spines['top'].set_color('#1C1C1C')
        # ax.spines['right'].set_color('#1C1C1C')
        # ax.spines['left'].set_color('#1C1C1C')
        # ax.spines['bottom'].set_color('#1C1C1C')


        # ax.set_yticks([i - 0.1 for i in range(len(y_labels))])  # Move ticks down slightly
        # ax.set_yticklabels(y_labels)  # Set y-ticks to be the labels
        # ax.tick_params(axis='x', colors='white')  # Change the color of x-axis ticks
        # ax.tick_params(axis='y', colors='white')      

        # adjust the position of the bottome spline to move it up
        # plt.gca().spines['bottom'].set_position(('outward', -90)) 

        # Create a canvas and add the plot to it
        canvas = FigureCanvasQTAgg(fig)
        canvas.draw()
        # canvas.get_tk_widget().grid(row =1, column=0, columnspan=3, padx = 25, pady=10, sticky='w')
        ax.set_facecolor("#0f0f0f")
        fig.patch.set_facecolor("#0f0f0f")
        fig.subplots_adjust(left=0.2, right=0.9, top=.65, bottom=-.50)
        ax.margins(y=0.1)  # Reduce marg    ins around the plot
        self.canvass = canvas

        # returns the legth of a simple widget
    # def get_next_row(self, widget):
    #     next_row = len(widget)
    #     return next_row


class GoalProgress:
    def __init__(self, data):
        self.data_stream = data
        self.canvass = QProgressBar()
        goals = self.data_stream.file_manager.file_cabinet.budget_folder['goals']
        amount = float(goals[0]['amount']) if goals else 500.


        # savings_goal = self.data_stream.file_manager.file_cabinet.budget_folder['goals']
        # amount = float(savings_goal['amount']) if 'amount' in savings_goal else 0.
        current_savings = query.monthly_savings()
        if not current_savings:
            current_savings = 200
        print(f" my savings gal is currently {amount}")

        # Create values for stacked bars
        # values = [current_savings, amount - current_savings]  
        # # labels = ["Saved", "Remaining"]

        # # # Define a gradient color palette
        # colors = list(reversed(sns.dark_palette("#182d", n_colors=2)))  

        # # # Create plot
        # fig, ax = plt.subplots(figsize=(50, 1))  # Adjust size as needed
        # height = 0.9  # Height of the bar
        # ax.set_ylim(-0.8, 0.8)  # Set y-limits to center the bar
        # # Plot the first segment (saved amount)
        # ax.barh(["Progress"], values[0], color=colors[0], label="Saved", height=height)

        # # # Plot the second segment (remaining amount) at the right position, 
        # ax.barh(["Progress"], values[1], left=values[0], color=colors[1], label="Remaining", height=height)
        # # Add labels and title')
        # self.canvass = FigureCanvasQTAgg(fig)
        
        # # canvas.get_tk_widget().grid(column=1, row=2, padx=(0,10), pady=10, sticky='ew')

        # Clean up axes for a minimalist look
        # ax.set_xticks([])
        # ax.set_yticks([])
        # ax.spines["top"].set_visible(False)
        # ax.spines["right"].set_visible(False)
        # ax.spines["left"].set_visible(False)
        # ax.spines["bottom"].set_visible(False)
        # fig.patch.set_facecolor("#D1CDCD")
        # ax.set_facecolor("#1C1C1C")
        # self.canvass.draw()


        



        self.canvass.setMinimum(0)
        self.canvass.setMaximum(int(amount))
        self.canvass.setValue(int(current_savings))
        self.canvass.setTextVisible(True)
        self.canvass.setFormat(f"${current_savings:.2f} / ${amount:.2f}")
        # self.canvass.setMinimumHeight(30)  # ← Force it to take space
        self.canvass.setStyleSheet("QProgressBar { border: 2px solid red; }")  # 
        print(f"the canvass has been set for th eprogress bar....")
        print(self.canvass)
        self.canvass.setStyleSheet("""
    QProgressBar {
        border: 1px solid #555;
        border-radius: 5px;
        background-color: #2b2b2b;
        text-align: center;
        color: white;
        height: 25px;
    }
    QProgressBar::chunk {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                    stop:0 #05B8CC, stop:1 #0A4D5C);
        border-radius: 5px;
    }
""")


class Spending(QObject):

    hover_detected = Signal(str)
    def __init__(self):
        super().__init__()
        
        self.expenses = q.query_expense_groups()
        self.canvass = None
        self.ax = None
        self.figure = None
        
        self.generate_pie_plot()
        print(f"Source:   {self}   methid:  init")
        print(f" plat ax:   {self.ax}")
        # self.canvass.mpl_connect('motion_notify_event', self.on_hover)

    def generate_pie_plot(self):
            print(f" Source:   {self}   method: generate pie plot")
            print("accessing data............")
            print(self.expenses)
            print(self.expenses)
            # grocery_expenses, misc_expenses, transportation_espenxses = self.query_expense_groups()
            values = [values for values in self.expenses.values() ] if self.expenses else []
            labels = [key for key in self.expenses.keys()] if self.expenses else []
            if sum(values) == 0:
                values = [1]  # Placeholder value
                labels = ["No Data"]
                plt.pie(x=values, labels=labels, colors=['black'], autopct='', startangle=90)
            else:
                colors = sns.color_palette('tab10') #['red', 'midnightblue', 'yellow']
                sns.set_style('white')
                fig =plt.figure(figsize = (3, 3))
                explode = [0.1] * len(values) # explode all slices
                plt.pie(x =values, labels = labels, colors=colors, textprops={'color':"#ffffff", 'fontsize': 12, 'weight': 'bold'}, autopct='%1.1f%%', explode=explode, shadow=True, startangle=90, radius = 1, pctdistance=.5)
                plt.title("Spending Overview", fontdict={'fontsize': 16, 'color': 'steelblue'}, loc='left', pad=13)
                canvas = FigureCanvasQTAgg(fig)
                self.figure, self.ax = plt.subplots() 
                fig.subplots_adjust(top=0.8)
                canvas.draw()
                # canvas.get_tk_widget().place(x=150, y=350, bordermode='outside')
                #ax.set_facecolor("#1C1C1C")
                fig.patch.set_facecolor("#0f0f0f")
                self.canvass = canvas


    # def on_hover(self, event):
    #         print(" a hover even has occured")
    #         print(f"inaxes: {event.inaxes}")
    #         print(f"self.ax: {self.ax}")
    #         ax = self.figure.axes[0] if self.figure.axes else None
    #         print(f"event.inaxes: {event.inaxes}  ax: {ax}")
    #         for ax in self.figure.axes:
    #             for wedge in self.ax.patches:
    #                 if wedge.contains(ax)[0]:
    #                     print("found label lfrom wedge")
    #                     label = wedge.get_label()
    #                     print(f"label:  {label}")
    #                     account = self.expenses.get(label, {})
    #                     self.hover_detected.emit(label)
    #                     return
    #         self.hover_detected.emit({})  # empty dict clears the display