



from app.accounting import computations  as comp


def update_overview(package:dict):
    overview_map = {}

    incomes = package['incomes']
    bills = package['bills']
    allocations = package['allocations']

    fixed = package['fixed_occurrences']
    variable = package['variable_occurrences']
    base = package['count']
    if bills:
        total_fixed_expenses = round(comp.total_fixed_expenses(bills), 2)
    else:
        total_fixed_expenses = 0.00
    projected_income = round(comp.total_projected_income(incomes), 2)
    varibable_expenses = round(comp.total_variable_expenses(allocations), 2)
    total_obligations = round(total_fixed_expenses + varibable_expenses, 2)
    period_obligatons = round(comp.allocated_expenses(fixed, base), 2)
    period_allocations = round(comp.allocated_expenses(variable, base), 2)
    total_period_allocations = round(period_obligatons + period_allocations, 2)

    print(f"bills: {bills}")
    print(f"base: {base}")
    print(f"projected_incoes:  {projected_income}")
    overview_map['total_obligations'] = f"${comp.total_obligations(fixed = total_fixed_expenses, variable=varibable_expenses)}"
    overview_map['total_projected_income'] = f"${projected_income}"  # needs a list of projected values for all projections for all incomes
    overview_map['total_fixed_expenses'] = f"${total_fixed_expenses if total_fixed_expenses else 0.00}"
    overview_map['monthly_allocations'] = f"${varibable_expenses}"
    overview_map['monthly_available_funds'] = f"${projected_income - total_obligations}"
    overview_map['total_obligations'] = f"${total_fixed_expenses + varibable_expenses}"
    overview_map['period_obligations'] = f"${period_obligatons}"
    overview_map['period_allocations'] = f"${period_allocations}"
    print(f"total_fixed_expenses: {overview_map['total_fixed_expenses']}")

    if not incomes:
        overview_map['period_income'] = '0.00'
        overview_map['spending_money'] = '0.00'
    else:
        overview_map['period_income'] = f"${incomes[0]:,.2f}" if incomes else "0.00"
        overview_map['spending_money'] = f"{float(incomes[0] - total_period_allocations)}"
    overview_map['total_period_obligatons'] = f"{total_period_allocations}"
    available_funds = comp.available_funds(projected_income, total_obligations)
    overview_map['available_funds'] = f"${available_funds}"
    return overview_map
    
    # overview_map['available_funds'] = f"${comp.available_funds(total_income, total_obligations):,.2f}"

    # monthly_label = QLabel('Monthly Breakdown')
    # monthly_label.setStyleSheet(""" QLabel {color: #4682b4; background-color: transparent; font-size: 22px; font-family: 'Nexa'; font-weight: 'bold'; letter-spacing: 2px; }""")
    # monthly_grid.addWidget(monthly_label, 0, 0)

    # monthly_obligations_lable = QLabel(f'Monthly Obligations')
    # monthly_obligations_lable.setObjectName('monthly_obligations')
    # monthly_obligations_lable.setStyleSheet(""" QLabel#monthly_obligations {color: #D1D1D1; background-color: transparent; font-size: 22px; font-family: 'Nexa'; font-weight: 'bold'; letter-spacing: 2px; }""")    
    # monthly_grid.addWidget(monthly_obligations_lable, 1, 0)

    # monthly_grid.setSpacing(5) 
    # monthly_grid.columnStretch(1)